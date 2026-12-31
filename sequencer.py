# sequencer.py - what is playing: matrix rows, tone clock fields or an arpeggio
import logic
import toneclock

FORMS = ('P', 'R', 'I', 'RI')
FLIP_DIR = {'P': 'R', 'R': 'P', 'I': 'RI', 'RI': 'I'}      # DIR toggle
FLIP_MODE = {'P': 'I', 'I': 'P', 'R': 'RI', 'RI': 'R'}     # MODE toggle


class Mode:
    # Plain class constants: MicroPython has no enum module.
    MATRIX = 'matrix'
    CLOCK = 'clock'
    ARP = 'arp'
    ALL = (MATRIX, CLOCK, ARP)


# Arpeggio directions. Each turns the chord (sorted low to high) into the
# order it is played in; the pattern then repeats.
ARP_DIRS = ('up', 'down', 'up-down', 'down-up', 'up-down+', 'down-up+',
            'converge', 'diverge', 'as played')


def arp_order(low_high, picked, d):
    n = low_high
    if len(n) < 2:
        return list(n)
    if d == 'up':
        return list(n)
    if d == 'down':
        return n[::-1]
    if d == 'up-down':                       # C E G E   (ends not repeated)
        return n + n[-2:0:-1]
    if d == 'down-up':                       # G E C E
        r = n[::-1]
        return r + r[-2:0:-1]
    if d == 'up-down+':                      # C E G G E C   (ends repeated)
        return n + n[::-1]
    if d == 'down-up+':                      # G E C C E G
        return n[::-1] + n
    if d == 'converge':                      # outside in: C G E
        out, lo, hi = [], 0, len(n) - 1
        while lo <= hi:
            out.append(n[lo])
            if hi != lo:
                out.append(n[hi])
            lo += 1
            hi -= 1
        return out
    if d == 'diverge':                       # inside out: converge backwards
        return arp_order(n, picked, 'converge')[::-1]
    return list(picked)                      # 'as played': the order you picked them in


class Sequencer:
    FORMS = FORMS
    def __init__(self):
        self.mode = Mode.MATRIX     # Mode.MATRIX, Mode.CLOCK or Mode.ARP
        self.form = 'P'
        self.num = 0                # matrix: which P/R/I/RI (0..11)
        self.hour = 1               # clock: 1..12
        self.variant = 0            # clock: which twelve-tone field
        self.loop = True            # clock: True = loop one triangle (trichord), False = whole field
        self.group = 0              # clock: which triangle is looping (0..3)
        self.arp_notes = []         # arp: picked pitch classes, in the order picked
        self.arp_dir = 'up'         # arp: one of ARP_DIRS
        self.cursor = 0             # arp: note under the knob (0..11)
        self.transpose = 0          # 0..11, 0 = C
        self.octave = 1             # base octave of the CV output
        self.v2mode = 'off'         # voice 2: 'off', 'canon' or 'mirror'
        self.v2shift = 3            # canon: steps behind voice 1 (1..11)
        self.v2trans = 0            # voice 2: extra semitones (0..11)
        self.v2oct = 1              # voice 2: base octave
        self.pc2 = None             # pitch class of voice 2 for the step just played
        self.step = 0
        self.items = []             # [(pitch class, cell or pc), ...]
        self.items2 = []            # voice 2 mirror line: [pitch class, ...]
        self.items_next = []        # voice 2 on TRIG IN 2: next row / next triangle
        self.keys_next = []         # their screen positions
        self.form_now = 'P'
        self.groups = []
        self.full = True
        self.m0 = None
        self.new_matrix()

    # ---- data
    def new_matrix(self):
        self.m0 = logic.matrix(logic.new_row())

    def matrix(self):
        return logic.transposed(self.m0, self.transpose)

    def variants(self):
        return toneclock.variants(self.hour)

    def toggle_note(self, pc):
        """Arp: add or remove a note. The last note cannot be removed."""
        if pc in self.arp_notes:
            if len(self.arp_notes) > 1:
                self.arp_notes.remove(pc)
        else:
            self.arp_notes.append(pc)

    def arp_chord(self):
        """Picked notes low to high, transposed. Values above 11 are the next
        octave up, so 'up' really goes up."""
        if not self.arp_notes:                   # start with the row's first three notes
            self.arp_notes = list(self.m0[0][:3])
        t = self.transpose
        return sorted(p + t for p in self.arp_notes), [p + t for p in self.arp_notes]

    def build(self, dir_flip=False, mode_flip=False):
        """Work out the notes to play. Call after any change."""
        if self.mode == Mode.ARP:
            low_high, picked = self.arp_chord()
            notes = arp_order(low_high, picked, self.arp_dir)
            if dir_flip:
                notes = notes[::-1]
            self.items = [(n, n % 12) for n in notes]
            self.items2 = [low_high[0] + low_high[-1] - n for n in notes]   # mirror: upside down
            self.items_next = notes                  # TRIG IN 2: same arpeggio, own clock
            self.keys_next = [n % 12 for n in notes]
            self.groups, self.full = [sorted(p % 12 for p in picked)], True
        elif self.mode == Mode.MATRIX:
            f = self.form
            if mode_flip:
                f = FLIP_MODE[f]
            if dir_flip:
                f = FLIP_DIR[f]
            self.form_now = f
            m = self.matrix()
            self.items = [(m[r][c], (r, c)) for r, c in logic.path(self.m0, f, self.num)]
            f2 = FLIP_MODE[f]                       # mirror: P<->I, R<->RI, same number
            self.items2 = [m[r][c] for r, c in logic.path(self.m0, f2, self.num)]
            cells = logic.path(self.m0, f, self.num)    # next row (or column) down
            if cells[0][0] == cells[1][0]:
                nxt = [((r + 1) % 12, c) for r, c in cells]
            else:
                nxt = [(r, (c + 1) % 12) for r, c in cells]
            self.items_next = [m[r][c] for r, c in nxt]
            self.keys_next = nxt
        else:
            self.variant %= self.variants()
            self.groups, self.full = toneclock.field(self.hour, self.variant, self.transpose)
            if self.loop:
                self.group %= len(self.groups)
                notes = list(self.groups[self.group])
                nxt = list(self.groups[(self.group + 1) % len(self.groups)])
            else:
                notes = [n for g in self.groups for n in g]
                nxt = notes[3:] + notes[:3]            # the field from the next triangle
            if dir_flip:
                notes = notes[::-1]
                nxt = nxt[::-1]
            self.items_next = nxt
            self.keys_next = nxt
            self.items = [(n, n) for n in notes]
            self.items2 = notes[::-1]               # mirror: the field backwards
        self.step %= len(self.items)

    def line(self):
        """('row', r) or ('col', c) for the matrix highlight."""
        r, c = self.items[0][1]
        r2, c2 = self.items[1][1]
        return ('row', r) if r == r2 else ('col', c)

    def name(self):
        if self.mode == Mode.MATRIX:
            return '%s%d' % (self.form_now, self.num)
        if self.mode == Mode.ARP:
            return 'ARP %s' % self.arp_dir
        return 'Hour %s' % toneclock_roman(self.hour)

    # ---- playing
    def next(self):
        """Advance one step. Returns (pitch class, key, wrapped)."""
        pc, key = self.items[self.step]
        self.pc2 = self.voice2(self.step)
        self.step += 1
        wrapped = self.step >= len(self.items)
        if wrapped:
            self.step = 0
        return pc, key, wrapped

    def voice2(self, i):
        """Pitch class voice 2 plays on step i, or None when voice 2 is off."""
        if self.v2mode == 'canon':
            pc = self.items[(i + self.v2shift) % len(self.items)][0]
        elif self.v2mode == 'mirror':
            pc = self.items2[i % len(self.items2)]
        else:
            return None
        if self.mode == Mode.ARP:                # keep the octave: the arp spans more than 12
            return pc + self.v2trans
        return (pc + self.v2trans) % 12

    def voice2_next(self, i):
        """Pitch class voice 2 plays on its own trigger, step i."""
        pc = self.items_next[i % len(self.items_next)] + self.v2trans
        return pc if self.mode == Mode.ARP else pc % 12

    @staticmethod
    def toneclock_roman(h):
        return toneclock_roman(h)

    def semis(self, pc):
        return pc + 12 * self.octave

    def semis2(self, pc):
        return pc + 12 * self.v2oct


def toneclock_roman(h):
    return ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII')[h - 1]
