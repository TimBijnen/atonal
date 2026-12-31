# state.py - remember the user's settings across power cycles
#
# The settings live in /state.json on the Pico's flash. They are saved a few
# seconds after the last change (SAVE_DELAY_MS), so turning the knob through
# ten rows writes the flash once, not ten times.
#
# Timing note: while MicroPython writes to flash, the second core (the timing
# engine) is paused for a moment (typically 10 to 50 ms). That is why the
# module only saves after a change you made yourself (knob, button, menu),
# never because of RST in or the demo, and never in demo mode. Set SAVE_STATE = False in config.py to switch
# saving off completely.

import json
import os
import time
import config
import logic
import display as D
from sequencer import Mode, ARP_DIRS

PATH = '/state.json'
TMP = '/state.tmp'
VERSION = 1

# Sequencer fields to remember, with a check for each value.
SEQ = {
    'mode': lambda v: v in Mode.ALL,
    'form': lambda v: v in ('P', 'R', 'I', 'RI'),
    'num': lambda v: v in range(12),
    'hour': lambda v: v in range(1, 13),
    'variant': lambda v: isinstance(v, int) and v >= 0,
    'transpose': lambda v: v in range(12),
    'octave': lambda v: v in range(0, 5),
    'loop': lambda v: v in (True, False),
    'group': lambda v: v in range(4),
    'arp_notes': lambda v: (isinstance(v, list) and 0 < len(v) <= 12
                            and len(set(v)) == len(v) and all(p in range(12) for p in v)),
    'arp_dir': lambda v: v in ARP_DIRS,
    'cursor': lambda v: v in range(12),
    'v2mode': lambda v: v in ('off', 'canon', 'mirror'),
    'v2shift': lambda v: v in range(1, 12),
    'v2trans': lambda v: v in range(12),
    'v2oct': lambda v: v in range(0, 5),
}
APP = {
    'clock_src': lambda v: v in ('ext', 'int'),        # demo is never remembered
    'bpm': lambda v: isinstance(v, int) and 20 <= v <= 400,
    'gate_pct': lambda v: isinstance(v, int) and 5 <= v <= 95,
    'v2_clock': lambda v: v in ('auto', 'v1', 'own'),
}


def _row_ok(row):
    return isinstance(row, list) and sorted(row) == list(range(12))


def snapshot(app):
    """Everything worth remembering, as a plain dict."""
    q = app.seq
    d = {'v': VERSION, 'row': list(q.m0[0]),
         'strict': logic.CHORDS is logic.STRICT, 'names': D.USE_NAMES}
    for k in SEQ:
        v = getattr(q, k)
        d[k] = list(v) if isinstance(v, list) else v    # a copy, so later edits show up as changes
    for k in APP:
        d[k] = getattr(app, k)
    if d['clock_src'] not in ('ext', 'int'):
        d.pop('clock_src')
    return d


def load(app):
    """Apply the saved settings. Bad or missing values keep their default."""
    try:
        with open(PATH) as f:
            d = json.load(f)
    except (OSError, ValueError):
        return False
    if not isinstance(d, dict) or d.get('v') != VERSION:
        return False
    q = app.seq
    if _row_ok(d.get('row')):
        q.m0 = logic.matrix(d['row'])
    for k, ok in SEQ.items():
        if k in d and ok(d[k]):
            setattr(q, k, d[k])
    for k, ok in APP.items():
        if k in d and ok(d[k]):
            setattr(app, k, d[k])
    if d.get('strict') in (True, False):
        logic.set_strict(d['strict'])
    if d.get('names') in (True, False):
        D.USE_NAMES = d['names']
    return True


def save(d):
    try:
        with open(TMP, 'w') as f:
            json.dump(d, f)
        try:
            os.remove(PATH)
        except OSError:
            pass
        os.rename(TMP, PATH)
        return True
    except OSError:
        return False


class Saver:
    """touch() after every change the user makes (knob, button, menu).
    poll() from the UI loop saves once the user has been quiet for
    SAVE_DELAY_MS. Changes the module makes by itself (RST in, demo)
    never cause a write on their own."""

    def __init__(self, app):
        self.on = getattr(config, 'SAVE_STATE', True)
        self.delay = getattr(config, 'SAVE_DELAY_MS', 3000)
        self.saved = snapshot(app)
        self.dirty = False
        self.t = 0

    def touch(self):
        self.dirty = True
        self.t = time.ticks_ms()

    def poll(self, app):
        if not (self.on and self.dirty):
            return
        if time.ticks_diff(time.ticks_ms(), self.t) < self.delay:
            return
        self.dirty = False
        if app.clock_src == 'demo':           # demo changes things by itself
            return
        d = snapshot(app)
        if d != self.saved and save(d):
            self.saved = d
