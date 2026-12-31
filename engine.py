# engine.py - the timing core: clock in/out, trigger inputs, reset, DAC writes,
# gates and triggers.
#
# Timing comes first. This code runs on its own on the second core
# (core 1), so screen drawing, the menu and garbage collection on core 0
# can never delay a note.
#
# Rules for this file (they keep core 1 fast and steady):
#   - no memory allocation inside poll() / _play(): no new lists, strings,
#     tuples or floats. Everything the engine needs is prepared by core 0
#     in a Pattern (the DAC bytes for every step are ready-made).
#   - only the engine uses I2C. Core 0 never touches the DAC bus.
#   - core 0 talks to the engine only through set_pattern(), set_clock(),
#     set_v2_mode() and the event ring (ev_*), which the engine fills.
#
# Clocking
#   CLOCK IN    master clock (menu Clock = ext). Clock = int / demo: internal tempo.
#   CLOCK OUT   copy of the master clock, so Seri can clock the rest of the rack.
#   TRIG IN 1   a cable here takes voice 1 over: it steps on these triggers.
#   TRIG IN 2   a cable here takes voice 2 over: it plays the next row / next
#               triangle on these triggers. Otherwise voice 2 steps with voice 1.
# Is a cable in? With switched jacks and a probe pin (PIN_PROBE) the engine
# checks the jack itself. Without them it guesses from activity: the first
# trigger takes the voice over; when triggers stop it lets go again.

import time
from machine import Pin
import config

EXT = 0          # clock source: CLOCK IN
INT = 1          # clock source: internal tempo (also used for demo mode)
V2_FOLLOW = 0    # voice 2 steps with voice 1
V2_OWN = 1       # voice 2 always steps on TRIG IN 2
V2_AUTO = 2      # voice 2 steps on TRIG IN 2 while a cable is in (or triggers arrive)
EVN = 16         # size of the event ring
PROBE_US = 10000  # check the jacks every 10 ms


def _cfg(name, default):
    return getattr(config, name, default)


class TrigIn:
    """One trigger input: level, edges, activity and plug state."""

    def __init__(self, pin_no, inv):
        if pin_no is None:
            self.p = None
        else:
            self.p = Pin(pin_no, Pin.IN, None if inv else Pin.PULL_DOWN)
        self.inv = inv
        self.last = self.read()
        self.t = 0               # time of the last rising edge
        self.iv = 0              # time between the last two rising edges
        self.active = False      # activity detection: triggers arrive
        self.empty = True        # probe detection: no cable in the jack
        self.votes = 0

    def read(self):
        if self.p is None:
            return 0
        return self.p.value() ^ self.inv

    def edge(self, now):
        """Read the input. Returns 1 on a rising edge, -1 on a falling edge."""
        v = self.read()
        e = 0
        if v and not self.last:
            iv = time.ticks_diff(now, self.t)
            self.iv = iv if iv < 60000000 else 0   # ignore gaps over 60 s
            self.t = now
            self.active = True
            e = 1
        elif self.last and not v:
            e = -1
        self.last = v
        return e

    def timed_out(self, now, auto_us):
        """Activity detection: no triggers for a while (at least auto_us,
        or 3x the last trigger interval, so slow clocks keep working)."""
        lim = self.iv * 3
        if lim < auto_us:
            lim = auto_us
        return time.ticks_diff(now, self.t) > lim

    def vote(self, empty_now):
        """Probe detection, debounced: 3 equal readings in a row."""
        if empty_now == self.empty:
            self.votes = 0
            return False
        self.votes += 1
        if self.votes >= 3:
            self.empty = empty_now
            self.votes = 0
            self.last = self.read()
            return True
        return False


class Pattern:
    """Everything the engine needs to play one row or field.

    steps: tuple of (dac1, dac2, key, pc, pc2, dac2n, pc2n, key2n) per step
        dac1, dac2  ready-made DAC payload bytes, or None (no DAC / voice off)
        key         what the screen highlights (matrix cell or note)
        pc, pc2     pitch classes, for the screen
        dac2n, pc2n voice 2 on its own trigger: the next row / next triangle
        key2n       where that voice 2 note is on the screen
    view: what the screen should show while this pattern plays
    """

    def __init__(self, steps, view):
        self.steps = steps
        self.n = len(steps)
        self.view = view


class Engine:
    def __init__(self, out):
        self.i2c = out.i2c
        self.a1 = out.addr(0)
        self.a2 = out.addr(1)
        self.on = 0 if config.INVERT_OUTPUTS else 1
        self.off = 1 - self.on
        self.gate, self.gate2 = out.gate, out.gate2
        self.trig, self.end, self.led = out.trig, out.end, out.led
        co = _cfg('PIN_CLOCK_OUT', None)
        self.cout = Pin(co, Pin.OUT, value=self.off) if co is not None else None

        inv = 1 if _cfg('INVERT_INPUTS', False) else 0
        self.cin = TrigIn(_cfg('PIN_CLOCK_IN', None), inv)
        self.t1 = TrigIn(_cfg('PIN_TRIG1_IN', _cfg('PIN_CLK_IN', 2)), inv)
        self.t2 = TrigIn(_cfg('PIN_TRIG2_IN', 0), inv)
        self.rst = TrigIn(config.PIN_RST_IN, inv)
        pr = _cfg('PIN_PROBE', None)
        self.probe = Pin(pr, Pin.OUT, value=0) if pr is not None else None
        self.probe_t = time.ticks_us()
        self.auto_us = _cfg('TRIG_AUTO_MS', _cfg('V2_AUTO_MS', 4000)) * 1000
        self.rst_n = 0               # resets seen (core 0: next triangle)
        self.inp_n = 0               # input state changes (core 0: status line)

        self.v1_eff = False          # True: voice 1 is on TRIG IN 1 right now
        self.v2_mode = V2_AUTO
        self.v2_eff = False          # True: voice 2 is on TRIG IN 2 right now
        self.step2 = 0
        self.gate2_up = False
        self.v2_pc = -1              # last pitch class voice 2 played (-1 = none)
        self.v2_key = None           # its screen position
        self.v2_n = 0                # voice 2 changes (core 0: screen refresh)

        self.pattern = None
        self.pending = None          # next pattern, set by core 0
        self.pending_row = False     # True: wait for the start of a row
        self.step = 0

        self.src = INT
        self.period = 500000         # us per step (internal clock)
        self.gate_len = 250000       # us (internal clock)
        self.trig_len = config.TRIG_MS * 1000
        self.next_t = time.ticks_us()
        self.gate_up = False
        self.gate_follow = False     # gate 1 follows an input instead of a timer
        self.gate_t = 0
        self.trig_up = False
        self.trig_t = 0
        self.cout_up = False
        self.cout_t = 0

        # event ring: one entry per note played, read by core 0 for the screen
        self.ev_pat = [None] * EVN
        self.ev_i = [0] * EVN
        self.ev_wrap = [False] * EVN
        self.ev_w = 0                # number of events written so far
        self.dac_err = 0             # failed DAC writes (shown on the screen)

        self.alive = True
        self.running = False

    # ------------------------------------------------ called from core 0
    def set_pattern(self, pat, at_row_start=False):
        self.pending_row = at_row_start
        self.pending = pat           # one reference store: safe across cores

    def set_clock(self, src, bpm, gate_pct):
        period = 60000000 // bpm
        self.gate_len = period * gate_pct // 100
        self.period = period
        if src != self.src:
            self.next_t = time.ticks_us()
            self.src = src

    def set_v2_mode(self, mode):
        self.v2_mode = mode

    def stop(self):
        self.alive = False

    # ------------------------------------------------ the engine itself
    def run(self):
        """Endless loop for core 1."""
        self.running = True
        try:
            while self.alive:
                self.poll()
        finally:
            self._all_off()
            self.running = False

    def _probe(self, now):
        """Send a test pulse to the normal lugs of the jacks. An input that
        copies it has no cable in (the jack switch is closed)."""
        self.probe_t = now
        pb, t1, t2 = self.probe, self.t1, self.t2
        pb.value(1)
        time.sleep_us(30)
        a1 = t1.read()
        a2 = t2.read()
        pb.value(0)
        time.sleep_us(30)
        changed = t1.vote(a1 == 1 and t1.read() == 0)
        if t2.vote(a2 == 1 and t2.read() == 0):
            changed = True
        if changed:
            self.inp_n += 1

    def poll(self):
        now = time.ticks_us()

        if self.rst.edge(now) == 1:
            self.step = 0
            self.step2 = 0
            self.rst_n += 1

        if self.probe is not None and time.ticks_diff(now, self.probe_t) >= PROBE_US:
            self._probe(now)

        # ---- master clock: CLOCK IN or the internal tempo
        tick = False
        if self.src == EXT:
            e = self.cin.edge(now)
            if e == 1:
                tick = True
            if self.cout is not None and e != 0:          # CLOCK OUT copies CLOCK IN
                self.cout.value(self.on if e == 1 else self.off)
        elif time.ticks_diff(now, self.next_t) >= 0:
            self.next_t = time.ticks_add(self.next_t, self.period)
            if time.ticks_diff(now, self.next_t) > 0:    # fell far behind: restart
                self.next_t = time.ticks_add(now, self.period)
            tick = True
            if self.cout is not None:                     # CLOCK OUT: 50% square
                self.cout.value(self.on)
                self.cout_up = True
                self.cout_t = time.ticks_add(now, self.period // 2)

        # ---- voice 1: TRIG IN 1 when a cable is in, else the master clock
        e1 = self.t1.edge(now)
        if self.probe is not None:
            v1 = not self.t1.empty
        else:
            v1 = self.t1.active
            if v1 and not (self.gate_up and self.gate_follow) and self.t1.timed_out(now, self.auto_us):
                self.t1.active = False
                v1 = False
        if v1 != self.v1_eff:
            self.v1_eff = v1
            self.inp_n += 1
            if self.gate_up and self.gate_follow:
                self._gate1_off()
        if v1:
            if e1 == 1:
                self._play(now, True)
            elif e1 == -1 and self.gate_up:
                self._gate1_off()
        else:
            if tick:
                self._play(now, self.src == EXT)
            elif self.src == EXT and self.gate_up and self.gate_follow and not self.cin.last:
                self._gate1_off()                         # gate follows CLOCK IN

        # ---- voice 2: TRIG IN 2 when a cable is in, else it follows voice 1
        e2 = self.t2.edge(now)
        if self.v2_mode == V2_OWN:
            v2 = True
        elif self.v2_mode == V2_FOLLOW:
            v2 = False
        elif self.probe is not None:
            v2 = not self.t2.empty
        else:
            v2 = self.t2.active
            if v2 and not self.gate2_up and self.t2.timed_out(now, self.auto_us):
                self.t2.active = False
                v2 = False
        if v2 != self.v2_eff:
            self.v2_eff = v2
            self.gate2.value(self.off)
            self.gate2_up = False
            self.inp_n += 1
            self.v2_n += 1
        if v2:
            if e2 == 1:
                self._play2()
            elif e2 == -1 and self.gate2_up:
                self.gate2.value(self.off)
                self.gate2_up = False

        # ---- timers
        if self.trig_up and time.ticks_diff(now, self.trig_t) >= 0:
            self.trig.value(self.off)
            self.end.value(self.off)
            self.led.value(0)
            self.trig_up = False
        if self.gate_up and not self.gate_follow and time.ticks_diff(now, self.gate_t) >= 0:
            self._gate1_off()
        if self.cout_up and time.ticks_diff(now, self.cout_t) >= 0:
            self.cout.value(self.off)
            self.cout_up = False

    def _gate1_off(self):
        self.gate.value(self.off)
        if not self.v2_eff:
            self.gate2.value(self.off)
        self.gate_up = False

    def _take_pending(self):
        p = self.pending
        if p is not None and (not self.pending_row or self.step == 0):
            self.pattern = p
            self.pending = None

    def _play2(self):
        """Voice 2 steps on its own trigger input."""
        self._take_pending()
        pat = self.pattern
        if pat is None:
            return
        j = self.step2
        if j >= pat.n:
            j = 0
        s = pat.steps[j]
        if s[5] is not None:
            try:
                self.i2c.writeto(self.a2, s[5])
            except OSError:
                self.dac_err += 1
            self.gate2.value(self.on)
            self.gate2_up = True
            self.v2_pc = s[6]
            self.v2_key = s[7]
        j += 1
        if j >= pat.n:
            j = 0
        self.step2 = j
        self.v2_n += 1

    def _play(self, now, follow):
        """Voice 1 (and voice 2 when it follows) plays the next step.
        follow: the gate stays open as long as the input is high."""
        self._take_pending()
        pat = self.pattern
        if pat is None:
            return
        i = self.step
        if i >= pat.n:
            i = 0
        s = pat.steps[i]
        own = self.v2_eff

        # 1. pitch first, so it has settled when the gate opens
        try:
            if s[0] is not None:
                self.i2c.writeto(self.a1, s[0])
            if s[1] is not None and not own:
                self.i2c.writeto(self.a2, s[1])
        except OSError:
            self.dac_err += 1

        # 2. gates and trigger
        if self.gate_up:                            # legato: short gap to retrigger
            self.gate.value(self.off)
            if not own:
                self.gate2.value(self.off)
            time.sleep_us(200)
        self.gate.value(self.on)
        if not own:
            self.gate2.value(self.on if s[1] is not None else self.off)
        self.trig.value(self.on)
        self.led.value(1)
        self.gate_up = True
        self.gate_follow = follow
        self.gate_t = time.ticks_add(now, self.gate_len)
        self.trig_up = True
        self.trig_t = time.ticks_add(now, self.trig_len)

        # 3. next step, row end
        nxt = i + 1
        wrap = nxt >= pat.n
        if wrap:
            nxt = 0
            self.end.value(self.on)
        self.step = nxt

        # 4. tell core 0 (screen) what was played
        k = self.ev_w % EVN
        self.ev_pat[k] = pat
        self.ev_i[k] = i
        self.ev_wrap[k] = wrap
        self.ev_w += 1

    def _all_off(self):
        for p in (self.gate, self.gate2, self.trig, self.end):
            p.value(self.off)
        if self.cout is not None:
            self.cout.value(self.off)
        self.led.value(0)
