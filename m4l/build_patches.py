"""Generate the Max for Live patchers (Seri.maxpat, Seri Receiver.maxpat).

Run:  python3 build_patches.py
The .maxpat files are written next to this script. Paste them into a
Max MIDI Effect in Live (see README.md).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


class Patch:
    def __init__(self, width, height):
        self.boxes, self.lines, self.n = [], [], 0
        self.width, self.height = width, height

    def box(self, maxclass, txt=None, x=0, y=0, w=None, h=22, pres=None, **attrs):
        self.n += 1
        bid = 'obj-%d' % self.n
        b = {'id': bid, 'maxclass': maxclass, 'patching_rect': [x, y, w or max(40, 7 * len(txt or '') + 16), h]}
        if txt is not None:
            b['text'] = txt
        if pres:
            b['presentation'] = 1
            b['presentation_rect'] = pres
        b.update(attrs)
        self.boxes.append({'box': b})
        return bid

    def obj(self, text, x, y, **kw):
        return self.box('newobj', text, x, y, **kw)

    def msg(self, text, x, y, **kw):
        return self.box('message', text, x, y, **kw)

    def connect(self, a, b, outlet=0, inlet=0):
        self.lines.append({'patchline': {'source': [a, outlet], 'destination': [b, inlet]}})

    def save(self, name):
        d = {'patcher': {
            'fileversion': 1,
            'appversion': {'major': 8, 'minor': 5, 'revision': 0, 'architecture': 'x64', 'modernui': 1},
            'classnamespace': 'box',
            'rect': [80, 80, self.width, self.height],
            'openinpresentation': 1,
            'default_fontsize': 10.0,
            'boxes': self.boxes,
            'lines': self.lines,
        }}
        with open(os.path.join(HERE, name), 'w') as f:
            json.dump(d, f, indent=1)


def param(longname, ptype, **extra):
    v = {'parameter_longname': longname, 'parameter_shortname': longname, 'parameter_type': ptype}
    v.update(extra)
    return {'parameter_enable': 1, 'saved_attribute_attributes': {'valueof': v}}


def menu(p, name, items, x, y, pres, initial=0):
    return p.box('live.menu', None, x, y, w=pres[2], h=15, pres=pres,
                 **param(name, 2, parameter_enum=items, parameter_mmax=len(items) - 1,
                         parameter_initial=[initial], parameter_initial_enable=1))


def numbox(p, name, lo, hi, init, x, y, pres):
    return p.box('live.numbox', None, x, y, w=pres[2], h=15, pres=pres,
                 **param(name, 1, parameter_mmin=lo, parameter_mmax=hi, parameter_initial=[init],
                         parameter_initial_enable=1, parameter_unitstyle=0))


def label(p, text, pres):
    return p.box('comment', text, 0, 0, w=pres[2], h=18, pres=pres)


# ======================================================================= Seri
def seri():
    p = Patch(1400, 900)
    js = p.obj('js seri.js', 400, 400, w=200)

    # ---------------------------------------------------------- controls
    # Presentation grid: 6 columns of 70 px, 4 rows. Display on the right.
    W = 70
    col = lambda i: 8 + i * 76
    row = lambda j: 4 + j * 36
    made = []

    def ctl(lab, make, msg, c, r):
        k = len(made)
        px, py = 40 + (k % 6) * 150, 40 + (k // 6) * 80        # patching view position
        label(p, lab, [col(c), row(r), W + 4, 18])
        bid = make([col(c), row(r) + 16, W, 15])
        for bb in p.boxes:
            if bb['box']['id'] == bid:
                bb['box']['patching_rect'][:2] = [px, py]
        if msg:
            tgt = p.obj('prepend %s' % msg, px, py + 30)
            p.connect(bid, tgt)
            p.connect(tgt, js)
        made.append(bid)
        return bid

    ctl('Mode', lambda r: menu(p, 'Mode', ['Matrix', 'Clock', 'Arp'], 0, 0, r), 'mode', 0, 0)
    ctl('Form', lambda r: menu(p, 'Form', ['P', 'R', 'I', 'RI'], 0, 0, r), 'form', 1, 0)
    ctl('Row number', lambda r: numbox(p, 'Number', 0, 11, 0, 0, 0, r), 'num', 2, 0)
    ctl('Transpose', lambda r: numbox(p, 'Transpose', 0, 11, 0, 0, 0, r), 'transpose', 3, 0)
    ctl('Octave', lambda r: numbox(p, 'Octave', -2, 8, 3, 0, 0, r), 'octave', 4, 0)
    local = ctl('This track', lambda r: menu(p, 'Local out', ['voice 1', 'all', 'none'], 0, 0, r), None, 5, 0)

    ctl('Hour', lambda r: numbox(p, 'Hour', 1, 12, 1, 0, 0, r), 'hour', 0, 1)
    ctl('Field (0-3)', lambda r: numbox(p, 'Field', 0, 3, 0, 0, 0, r), 'field', 1, 1)
    ctl('Play', lambda r: menu(p, 'Play', ['triangle', 'field'], 0, 0, r), 'play', 2, 1)
    ctl('Triangle (0-3)', lambda r: numbox(p, 'Triangle', 0, 3, 0, 0, 0, r), 'triangle', 3, 1)
    ctl('Arp direction', lambda r: menu(p, 'Direction', ['up', 'down', 'up-down', 'down-up', 'up-down+',
                                                          'down-up+', 'converge', 'diverge', 'as played'], 0, 0, r),
        'arpdir', 4, 1)
    gate_dial = ctl('Gate %', lambda r: numbox(p, 'Gate', 5, 100, 50, 0, 0, r), None, 5, 1)

    srcs = ['off', 'mirror', 'canon', 'next', 'unison']
    for v in (2, 3, 4):
        ctl('Voice %d' % v, (lambda vv: lambda r: menu(p, 'Voice %d' % vv, srcs, 0, 0, r,
                                                       initial=1 if vv == 2 else 0))(v),
            'vsrc %d' % v, v - 2, 2)
        ctl('V%d semitones' % v, (lambda vv: lambda r: numbox(p, 'V%d trans' % vv, -36, 36, 0, 0, 0, r))(v),
            'vtrans %d' % v, v - 2, 3)
    ctl('Canon shift', lambda r: numbox(p, 'Canon shift', 1, 11, 3, 0, 0, r), 'shift', 3, 2)
    ctl('Reverse', lambda r: p.box('live.text', None, 0, 0, w=r[2], h=15, pres=r, mode=1,
                                    text='reverse', texton='reverse',
                                    **param('Reverse', 2, parameter_enum=['off', 'on'], parameter_mmax=1)),
        'reverse', 4, 2)
    rate = ctl('Rate', lambda r: menu(p, 'Rate', ['1/4', '1/8', '1/8T', '1/16', '1/16T', '1/32'], 0, 0, r,
                                      initial=3), None, 5, 2)
    nb = ctl('New row', lambda r: p.box('live.text', None, 0, 0, w=r[2], h=15, pres=r, mode=0,
                                         text='new row', texton='new row',
                                         **param('New row', 2, parameter_enum=['off', 'on'], parameter_mmax=1)),
             None, 3, 3)
    nr = p.msg('newrow', 900, 70)
    p.connect(nb, nr)
    p.connect(nr, js)

    # ---------------------------------------------------------- display
    ui = p.box('jsui', None, 900, 400, w=150, h=150, pres=[466, 4, 150, 150], filename='seri-ui.js',
               numinlets=1, numoutlets=1, outlettype=[''])
    p.connect(js, ui, 2)
    p.connect(ui, js)                         # arpnote <pc> from clicks
    status = p.msg('', 400, 700, w=600, pres=[8, 150, 450, 15])
    p.connect(js, status, 4)

    # ---------------------------------------------------------- storage (saved with the Live Set)
    route = p.obj('route row arpnotes', 650, 470)
    p.connect(js, route, 3)
    for i, nm in enumerate(('row', 'arpnotes')):
        setp = p.obj('prepend set', 650 + i * 130, 500)
        pat = p.obj('pattr seri_%s' % nm, 650 + i * 130, 530,
                    **param('seri_%s' % nm, 3, parameter_invisible=1))
        back = p.obj('prepend %s' % nm, 650 + i * 130, 560)
        p.connect(route, setp, i)
        p.connect(setp, pat)
        p.connect(pat, back)
        p.connect(back, js)

    # device ready: restore stored data first, then start
    ready = p.obj('live.thisdevice', 400, 200)
    tb = p.obj('t b b b', 400, 230)
    p.connect(ready, tb)
    p.connect(tb, js, 0)
    # (pattr objects output their value when banged)
    for b in p.boxes:
        if b['box'].get('text', '').startswith('pattr'):
            p.connect(tb, b['box']['id'], 1)

    # ---------------------------------------------------------- clock (Max scheduler, not JS)
    sel = p.obj('sel 0 1 2 3 4 5', 40, 630)
    p.connect(rate, sel)
    metro = p.obj('metro 16n @quantize 16n @active 1', 40, 700, w=220)
    for i, nv in enumerate(('4n', '8n', '8nt', '16n', '16nt', '32n')):
        m = p.msg('interval %s, quantize %s' % (nv, nv), 40 + i * 120, 660, w=115)
        p.connect(sel, m, i)
        p.connect(m, metro)

    sync = p.obj('plugsync~', 600, 600)
    chg = p.obj('change', 600, 630)
    st = p.obj('sel 1 0', 600, 660)
    p.connect(sync, chg)
    p.connect(chg, st)
    run = p.obj('gate 1 0', 40, 730)
    p.connect(chg, run)                       # play/stop opens/closes the clock
    p.connect(metro, run, 0, 1)
    zero = p.msg('0', 600, 690)
    stopm = p.msg('stop', 680, 690)
    p.connect(st, zero, 0)
    p.connect(st, stopm, 1)
    s_stop = p.obj('s ---stop', 680, 720)
    p.connect(stopm, s_stop)

    t3 = p.obj('t b b b', 40, 760)
    p.connect(run, t3)
    timer = p.obj('timer', 200, 790)
    p.connect(t3, timer, 2, 1)                # elapsed since last step
    p.connect(t3, timer, 1, 0)                # restart
    dur = p.obj('expr $f1 * $f2 / 100.', 200, 820, w=150)
    p.connect(timer, dur)
    p.connect(gate_dial, dur, 0, 1)
    clip = p.obj('clip 5. 10000.', 200, 850)
    p.connect(dur, clip)
    s_dur = p.obj('s ---dur', 200, 880)
    p.connect(clip, s_dur)

    stepi = p.obj('i', 40, 790)
    p.connect(t3, stepi, 0)
    p.connect(zero, stepi, 0, 1)              # transport start: begin at step 0
    mod1 = p.obj('% 12', 40, 820)
    p.connect(stepi, mod1)
    ti = p.obj('t i i', 40, 850)
    p.connect(mod1, ti)
    plus = p.obj('+ 1', 120, 850)
    p.connect(ti, plus, 1)
    mod2 = p.obj('% 12', 120, 880)
    p.connect(plus, mod2)
    p.connect(mod2, stepi, 0, 1)
    rlen = p.obj('route length', 400, 440)
    p.connect(js, rlen, 1)
    p.connect(rlen, mod1, 0, 1)
    p.connect(rlen, mod2, 0, 1)

    coll = p.obj('coll ---seri_steps', 40, 910, w=150)
    p.connect(js, coll, 0)
    p.connect(ti, coll, 0)
    p.connect(ti, ui, 0)                      # highlight the step on the display

    # ---------------------------------------------------------- voices -> notes
    unp = p.obj('unpack 0 0 0 0', 40, 940)
    p.connect(coll, unp)
    e1 = p.obj('expr $i1 != 2', 1000, 630)
    e2 = p.obj('expr $i1 == 1', 1100, 630)
    p.connect(local, e1)
    p.connect(local, e2)
    mf = p.obj('midiformat', 40, 1200)
    mo = p.obj('midiout', 40, 1230)
    p.connect(mf, mo)
    mi = p.obj('midiin', 300, 1170)
    p.connect(mi, mo)                         # pass incoming MIDI through
    r_stop = p.obj('r ---stop', 700, 1000)
    for v in range(4):
        x = 40 + v * 230
        sel_r = p.obj('sel -1', x, 970)
        p.connect(unp, sel_r, v)
        pk = p.obj('pack 0 100 0.', x, 1000)
        p.connect(sel_r, pk, 1)
        rd = p.obj('r ---dur', x + 100, 970)
        p.connect(rd, pk, 0, 2)
        tl = p.obj('t l l', x, 1030)
        p.connect(pk, tl)
        snd = p.obj('s seri_v%d' % (v + 1), x + 60, 1060)
        p.connect(tl, snd, 1)
        g = p.obj('gate 1 1', x, 1060)
        p.connect(e1 if v == 0 else e2, g)
        p.connect(tl, g, 0, 1)
        u3 = p.obj('unpack 0 0 0.', x, 1090)
        p.connect(g, u3)
        mk = p.obj('makenote 100 100', x, 1120)
        p.connect(u3, mk, 0, 0)
        p.connect(u3, mk, 1, 1)
        p.connect(u3, mk, 2, 2)
        p.connect(r_stop, mk)
        pk2 = p.obj('pack 0 0', x, 1150)
        p.connect(mk, pk2, 0, 0)
        p.connect(mk, pk2, 1, 1)
        chn = p.obj('loadmess %d' % (v + 1), x + 120, 1150)
        p.connect(pk2, mf)
        p.connect(chn, mf, 0, 6)               # voice N plays on MIDI channel N
    p.save('Seri.maxpat')


# ======================================================================= Receiver
def receiver():
    p = Patch(800, 600)
    label(p, 'Seri voice', [8, 4, 80, 18])
    vm = menu(p, 'Seri voice', ['1', '2', '3', '4'], 40, 40, [8, 20, 70, 15])
    label(p, 'Octave', [90, 4, 60, 18])
    om = numbox(p, 'Octave shift', -4, 4, 0, 200, 40, [90, 20, 50, 15])
    label(p, 'Channel', [150, 4, 60, 18])
    cm = numbox(p, 'Channel', 1, 16, 1, 300, 40, [150, 20, 50, 15])
    label(p, 'Plays the chosen voice of the Seri device on this track.', [8, 40, 230, 30])

    plus = p.obj('+ 1', 40, 70)
    p.connect(vm, plus)
    spr = p.obj('sprintf seri_v%ld', 40, 100)
    p.connect(plus, spr)
    setm = p.obj('prepend set', 40, 115)
    p.connect(spr, setm)
    rcv = p.obj('receive seri_v1', 40, 130)
    p.connect(setm, rcv)
    u3 = p.obj('unpack 0 0 0.', 40, 160)
    p.connect(rcv, u3)
    mul = p.obj('* 12', 200, 70)
    p.connect(om, mul)
    add = p.obj('+ 0', 40, 190)
    p.connect(u3, add, 0, 0)
    p.connect(mul, add, 0, 1)
    clip = p.obj('clip 0 127', 40, 220)
    p.connect(add, clip)
    mk = p.obj('makenote 100 100', 40, 250)
    p.connect(clip, mk, 0, 0)
    p.connect(u3, mk, 1, 1)
    p.connect(u3, mk, 2, 2)
    pk = p.obj('pack 0 0', 40, 280)
    p.connect(mk, pk, 0, 0)
    p.connect(mk, pk, 1, 1)
    mf = p.obj('midiformat', 40, 310)
    p.connect(pk, mf)
    p.connect(cm, mf, 0, 6)
    mo = p.obj('midiout', 40, 340)
    p.connect(mf, mo)
    mi = p.obj('midiin', 200, 310)
    p.connect(mi, mo)
    sync = p.obj('plugsync~', 400, 100)
    chg = p.obj('change', 400, 130)
    st = p.obj('sel 0', 400, 160)
    stop = p.msg('stop', 400, 190)
    p.connect(sync, chg)
    p.connect(chg, st)
    p.connect(st, stop)
    p.connect(stop, mk)                       # transport stop: release held notes
    p.save('Seri Receiver.maxpat')


if __name__ == '__main__':
    seri()
    receiver()
    print('written Seri.maxpat and Seri Receiver.maxpat')
