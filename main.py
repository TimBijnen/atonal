# main.py - twelve-tone sequencer: matrix mode, tone clock mode, menu, demo
#
# Two cores, timing first:
#   core 1  engine.py   clock in/out, trigger inputs, reset, DAC, gates. Nothing else.
#   core 0  this file   screen, encoder, menu, toggles, demo changes.
# A slow screen redraw on core 0 can make the highlight lag behind,
# but it never delays a note or a gate.
#
# Controls
#   turn encoder        play view: next/previous row number (matrix) or triangle (tone
#                       clock; menu > Play = field: next field). The hour only changes
#                       in the menu, so playing stays within it.
#   RST in              matrix: back to the first note. Tone clock (Play = triangle):
#                       next triangle.
#   click               open the menu
#   hold (0.7 s)        new row (matrix) / next field (tone clock) / pick note (arp)
#   Arp mode            turn the knob to move the cursor round the circle, hold
#                       to add or remove that note. Menu > Direction: up, down,
#                       up-down, down-up, up-down+, down-up+, converge, diverge,
#                       as played (the order you picked the notes).
#   Settings            remembered on the Pico (state.py), a few seconds after the
#                       last change. Toggles are read from the panel, not stored.
#   DIR toggle          play backwards (P<->R, I<->RI, clock reversed)
#   MODE toggle         swap rows and columns (P<->I)
#   CLOCK IN            master clock (menu Clock = ext); both voices step on it
#   CLOCK OUT           copy of the master clock (CLOCK IN or the internal tempo)
#   TRIG IN 1           a cable here takes voice 1 over: it steps on these triggers
#   TRIG IN 2           a cable here takes voice 2 over: it plays the next row (matrix)
#                       or the next triangle (tone clock) on these triggers
#                       (menu > V2 clock = auto; 'own' = always, 'v1' = never)
#   Voice 2             menu > Voice 2: off / canon / mirror (needs the second DAC)
#
# Clock sources (menu): ext = CLOCK IN, int = internal tempo, demo = internal
# tempo that also changes rows (matrix) or fields within the hour (tone clock) by itself.
# The status line shows T1 / T2 while a trigger input has taken a voice over.

import time
import display as D
import hw
import config
import engine as E
from sequencer import Sequencer, Mode, ARP_DIRS
from menu import Menu
import state


class App:
    def __init__(self):
        self.screen = D.init()
        self.out = hw.Outputs()
        self.enc = hw.Encoder(config.PIN_ENC_A, config.PIN_ENC_B)
        self.btn = hw.Button(config.PIN_ENC_SW)
        self.sw_dir = hw.Toggle(config.PIN_SW_DIR)
        self.sw_mode = hw.Toggle(config.PIN_SW_MODE)
        self.seq = Sequencer()
        self.menu = Menu(self)
        self.eng = E.Engine(self.out)

        self.clock_src = getattr(config, 'START_CLOCK', 'ext')   # 'ext', 'int' or 'demo'
        self.bpm = 120
        self.gate_pct = 50
        self.v2_clock = 'auto'       # 'auto': TRIG IN 2 takes voice 2 over when patched
                                     # 'v1': voice 2 follows voice 1, 'own': always TRIG IN 2
        self.v2_n = 0                # voice 2 notes seen (own clock)
        self.rst_n = 0               # RST in pulses seen
        self.inp_n = 0               # engine input changes seen (status line)
        self.latest = None           # last pattern sent to the engine
        self.latest_deferred = False
        self.rounds = 0              # completed rows, for demo mode
        self.flips = (self.sw_dir.flipped(), self.sw_mode.flipped())
        self.view = None             # what the top of the screen shows now
        self.ev_r = 0                # engine events read so far
        self.now_pat = None          # pattern + step of the last note played
        self.now_i = 0
        self.dac_err = 0

        if self.out.dac2_ok:                         # second DAC found: voice 2 on
            self.seq.v2mode = 'mirror'
        state.load(self)                             # the settings from last time
        self.saver = state.Saver(self)

        self.apply_clock()
        self.set_v2_clock(self.v2_clock)
        self.publish()
        self.draw_status(all_lines=True)

    # ---------------------------------------------------------- patterns
    def make_pattern(self):
        """Build everything the engine needs for the current settings."""
        q, out = self.seq, self.out
        q.build(*self.flips)
        steps = []
        for i, (pc, key) in enumerate(q.items):
            pc2 = q.voice2(i) if out.dac2_ok else None
            d1 = out.payload(q.semis(pc), 0)
            d2 = out.payload(q.semis2(pc2), 1) if pc2 is not None else None
            pcn = q.voice2_next(i) if out.dac2_ok else None
            d2n = out.payload(q.semis2(pcn), 1) if pcn is not None else None
            keyn = q.keys_next[i] if q.keys_next else None
            steps.append((d1, d2, key, pc, pc2, d2n, pcn, keyn))
        if q.mode == Mode.MATRIX:
            view = ('m', q.matrix(), q.line(), D.USE_NAMES)
        elif q.mode == Mode.ARP:
            view = ('a', q.groups, q.arp_dir, D.USE_NAMES)
        else:
            sub = 'field %d/%d' % (q.variant + 1, q.variants()) if q.full else 'no 12-tone field'
            view = ('c', q.groups, q.hour, sub, D.USE_NAMES)
        return E.Pattern(tuple(steps), view)

    def publish(self, at_row_start=False):
        """Send the current settings to the engine. Changes from the panel
        apply at once; toggle flips wait for the start of the next row."""
        pat = self.make_pattern()
        self.latest, self.latest_deferred = pat, at_row_start
        self.eng.set_pattern(pat, at_row_start)
        if not at_row_start:
            self.show_view(pat.view)

    def apply_clock(self):
        src = E.EXT if self.clock_src == 'ext' else E.INT
        self.eng.set_clock(src, self.bpm, self.gate_pct)

    # ---------------------------------------------------------- drawing
    def show_view(self, view):
        """Bring the top of the screen in line with a pattern's view."""
        old, self.view = self.view, view
        if old == view:
            return
        sc = self.screen
        if view[0] == 'm':
            _, m, (kind, i), _ = view
            if old is None or old[0] != 'm':
                sc.clear_top()                    # remove the clock face
            if old is None or old[0] != 'm' or old[1] != m or old[3] != view[3]:
                sc.matrix.show(m)
            sc.matrix.set_line(kind, i)
        elif view[0] == 'a':
            sc.clock.cursor = self.seq.cursor
            sc.clock.show(view[1], 1, view[2], title='ARP')
        else:
            sc.clock.cursor = None
            _, groups, hour, sub, _ = view
            sc.clock.show(groups, hour, sub)

    def draw_status(self, all_lines=False):
        if self.menu.open:
            return
        q, sc = self.seq, self.screen
        if q.mode == Mode.MATRIX:
            sc.line(0, 'MATRIX  %s' % q.name())
        elif q.mode == Mode.ARP:
            sc.line(0, 'ARP %s  %d notes' % (q.arp_dir, len(q.arp_notes)))
        else:
            tri = ' T%d' % (q.group % len(q.groups) + 1) if q.loop and q.groups else ''
            sc.line(0, 'CLOCK %s %d/%d%s' % (q.name()[5:], q.variant + 1, q.variants(), tri))
        self.draw_note()
        if all_lines:
            sc.line(2, 'Trans %s  Oct %d' % (D.NAMES[q.transpose], q.octave), D.DIM)
            trig = (' T1' if self.eng.v1_eff else '') + (' T2' if self.eng.v2_eff else '')
            if self.clock_src == 'ext':
                sc.line(3, 'Clock in' + trig, D.DIM)
            else:
                sc.line(3, '%s %d bpm%s' % ('DEMO' if self.clock_src == 'demo' else 'Int', self.bpm, trig), D.DIM)
            if self.eng.dac_err:
                dac = 'DAC errors: %d' % self.eng.dac_err
            elif self.out.dac_ok and self.out.dac2_ok and config.DAC_TYPE != 'MCP4728':
                dac = 'DAC 1+2 ok'
            else:
                dac = 'DAC ok' if self.out.dac_ok else 'No DAC (screen)'
            sc.line(4, dac, D.DIM)
            if q.mode == Mode.ARP:
                sc.line(5, 'Turn=note Hold=pick', D.DIM)
            else:
                sc.line(5, 'Click=menu Hold=new', D.DIM)

    def draw_note(self):
        if self.menu.open:
            return
        pat = self.now_pat
        if pat is None:
            self.screen.line(1, 'Note -')
            return
        pc, pc2 = pat.steps[self.now_i][3:5]
        if self.eng.v2_eff:
            pc2 = self.eng.v2_pc if self.eng.v2_pc >= 0 else None
        two = D.NAMES[pc2 % 12] if pc2 is not None else ''
        self.screen.line(1, 'Note %-3s %-3s %2d/%d' % (D.NAMES[pc % 12], two, self.now_i + 1, pat.n))

    def changed(self, what):
        """Something changed. what: 'top', 'line', 'new' or 'none'."""
        q = self.seq
        if what == 'new':
            if q.mode == Mode.MATRIX:
                q.new_matrix()
            else:
                q.variant = (q.variant + 1) % q.variants()
        self.apply_clock()            # tempo / gate / clock source may have changed
        self.publish()

    def set_v2_clock(self, mode):
        self.v2_clock = mode
        self.eng.set_v2_mode({'v1': E.V2_FOLLOW, 'own': E.V2_OWN, 'auto': E.V2_AUTO}[mode])

    def set_clock(self, src):
        self.clock_src = src
        self.apply_clock()

    # ---------------------------------------------------------- engine events
    def events(self):
        """Read what the engine played and update the screen. Only the
        latest note is drawn; if the screen fell behind, it skips ahead."""
        eng = self.eng
        if eng.rst_n != self.rst_n:                # RST in: next triangle
            self.rst_n = eng.rst_n
            q = self.seq
            if q.mode == Mode.CLOCK and q.loop:
                q.group = (q.group + 1) % len(q.groups)
                self.publish()
                self.draw_status()
        if eng.v2_n != self.v2_n:                  # voice 2 on its own clock
            self.v2_n = eng.v2_n
            key2 = eng.v2_key if eng.v2_eff else None
            if self.view and self.view[0] == 'm':
                self.screen.matrix.set_now2(key2 if isinstance(key2, tuple) else None)
            elif self.view:
                self.screen.clock.set_now2(key2 if isinstance(key2, int) else None)
            self.draw_note()
        if eng.inp_n != self.inp_n:                # a trigger input took over / let go
            self.inp_n = eng.inp_n
            self.draw_status(all_lines=True)
        w = eng.ev_w
        if w == self.ev_r:
            return
        if w - self.ev_r > E.EVN:
            self.ev_r = w - E.EVN
        wraps = 0
        k = 0
        while self.ev_r != w:
            k = self.ev_r % E.EVN
            if eng.ev_wrap[k]:
                wraps += 1
            self.ev_r += 1
        pat, i = eng.ev_pat[k], eng.ev_i[k]
        if pat is None:
            return
        for _ in range(wraps):
            self.rounds += 1
            if self.clock_src == 'demo':
                self.demo_next()
        if pat is not self.latest and not self.latest_deferred:
            return                                 # played before the last change: old news
        self.show_view(pat.view)                   # e.g. a toggle flip took effect
        self.now_pat, self.now_i = pat, i
        key = pat.steps[i][2]
        if pat.view[0] == 'm':
            self.screen.matrix.set_now(key)
        else:
            self.screen.clock.set_now(key)
        self.draw_note()
        if eng.dac_err != self.dac_err:
            self.dac_err = eng.dac_err
            self.draw_status(all_lines=True)

    def demo_next(self):
        """Demo: change something after every row. It stays in the current
        mode, and in tone clock mode it stays within the hour."""
        q, r = self.seq, self.rounds
        if q.mode == Mode.MATRIX:
            if r % 4 == 0:
                q.new_matrix()
            else:
                q.form = ('P', 'R', 'I', 'RI')[r % 4]
                q.num = (q.num + 5) % 12
        elif q.mode == Mode.ARP:
            q.arp_dir = ARP_DIRS[(ARP_DIRS.index(q.arp_dir) + 1) % len(ARP_DIRS)]
        elif q.loop and (q.group + 1) % len(q.groups):
            q.group += 1                                  # next triangle
        elif q.variants() > 1:
            q.group = 0
            q.variant = (q.variant + 1) % q.variants()   # next field, same hour
        else:
            q.group = 0
            q.transpose = (q.transpose + 5) % 12            # one field only: move it
        self.publish()
        self.draw_status(all_lines=False)

    # ---------------------------------------------------------- main loop
    def ui_step(self):
        # toggles: act at the start of the next row
        flips = (self.sw_dir.flipped(), self.sw_mode.flipped())
        if flips != self.flips:
            self.flips = flips
            self.publish(at_row_start=True)

        # encoder
        d = self.enc.delta()
        if d:
            self.saver.touch()
            if self.menu.open:
                self.menu.turn(d)
            else:
                q = self.seq
                if q.mode == Mode.ARP:                    # move the cursor round the circle
                    q.cursor = (q.cursor + d) % 12
                    self.screen.clock.set_cursor(q.cursor)
                else:
                    if q.mode == Mode.MATRIX:
                        q.num = (q.num + d) % 12
                    elif q.loop:
                        q.group = (q.group + d) % len(q.groups)       # other triangle
                    else:
                        q.variant = (q.variant + d) % q.variants()   # same hour, other field
                    self.publish()
                    self.draw_status()
        b = self.btn.poll()
        if b:
            self.saver.touch()
        if b == 'click':
            if self.menu.open:
                self.menu.click()
            else:
                self.menu.show()
        elif b == 'long':
            if self.seq.mode == Mode.ARP:              # add / remove the note under the cursor
                self.seq.toggle_note(self.seq.cursor)
                self.publish()
            else:
                self.changed('new')
            self.draw_status()
        self.menu.idle()

        self.events()
        self.saver.poll(self)

    def run(self):
        if config.ENGINE_CORE1:
            import _thread
            _thread.start_new_thread(self.eng.run, ())
            try:
                while True:
                    self.ui_step()
                    time.sleep_ms(2)
            finally:
                self.eng.stop()                   # Stop in Thonny also stops core 1
        else:
            while True:                           # single core: timing is less tight
                self.eng.poll()
                self.ui_step()
                self.eng.poll()


App().run()
