# sequencer.py - what is playing: matrix rows or tone clock fields
import logic
import toneclock

FORMS = ('P', 'R', 'I', 'RI')
FLIP_DIR = {'P': 'R', 'R': 'P', 'I': 'RI', 'RI': 'I'}      # DIR toggle
FLIP_MODE = {'P': 'I', 'I': 'P', 'R': 'RI', 'RI': 'R'}     # MODE toggle


class Mode:
    # Plain class constants: MicroPython has no enum module.
    MATRIX = 'matrix'
    CLOCK = 'clock'


class Sequencer:
    FORMS = FORMS
    def __init__(self):
        self.mode = Mode.MATRIX     # Mode.MATRIX or Mode.CLOCK
        self.form = 'P'
        self.num = 0                # matrix: which P/R/I/RI (0..11)
        self.hour = 1               # clock: 1..12
        self.variant = 0            # clock: which twelve-tone field
        self.loop = True            # clock: True = loop one triangle (trichord), False = whole field
        self.group = 0              # clock: which triangle is looping (0..3)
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

    def build(self, dir_flip=False, mode_flip=False):
        """Work out the 12 notes to play. Call after any change."""
        if self.mode == Mode.MATRIX:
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
        return (pc + self.v2trans) % 12

    def voice2_next(self, i):
        """Pitch class voice 2 plays on its own trigger, step i."""
        return (self.items_next[i % len(self.items_next)] + self.v2trans) % 12

    @staticmethod
    def toneclock_roman(h):
        return toneclock_roman(h)

    def semis(self, pc):
        return pc + 12 * self.octave

    def semis2(self, pc):
        return pc + 12 * self.v2oct


def toneclock_roman(h):
    return ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII')[h - 1]
