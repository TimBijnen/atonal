// seri.js - Seri for Max for Live: the musical logic.
//
// Runs in a [js seri.js] object (old Max JavaScript, ES5 only).
// It does NOT play notes itself: Max's [js] runs in the low-priority thread,
// so its timing wobbles. Instead it writes the whole pattern into a [coll]
// (one line per step, one MIDI pitch per voice, -1 = rest). The step counter,
// [coll] and [makenote] in the patch run on Max's scheduler, so timing stays
// tight. Same idea as the hardware: prepare in advance, play from a table.
//
// Inlet messages (from the live.* controls and the display):
//   mode i (0 matrix, 1 clock, 2 arp)   form i (0 P, 1 R, 2 I, 3 RI)   num i
//   transpose i   octave i   reverse i   newrow   strict i
//   hour i (1..12)   field i   play i (0 triangle, 1 field)   triangle i
//   arpdir i   arpnote pc (toggle)   arpclear
//   vsrc v i (voice 2..4: 0 off, 1 mirror, 2 canon, 3 next, 4 unison)
//   vtrans v i (semitones)   shift i (canon steps)
//   row ...12 numbers (restore from pattr)   arpnotes ... (restore)   ready
// Outlets:
//   0 to [coll]: clear / store i p1 p2 p3 p4
//   1 to the step counter: length n
//   2 to the display (jsui)
//   3 to storage: row ... / arpnotes ...
//   4 status text

autowatch = 1;
inlets = 1;
outlets = 5;

var VOICES = 4;
var FORMS = ['P', 'R', 'I', 'RI'];
var ARP_DIRS = ['up', 'down', 'up-down', 'down-up', 'up-down+', 'down-up+',
                'converge', 'diverge', 'as played'];
var VSRC = ['off', 'mirror', 'canon', 'next', 'unison'];
var NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];

// ------------------------------------------------------------ state
var S = {
    mode: 0, form: 0, num: 0, transpose: 0, octave: 3, reverse: 0, strict: 0,
    hour: 1, field: 0, play: 0, triangle: 0,
    arpdir: 0, arpnotes: [],
    vsrc: [0, 0, 1, 0, 0],          // index 2..4 used (voice 1 is always the main line); voice 2 starts on mirror
    vtrans: [0, 0, 0, 0, 0],
    shift: 3,
    row: null
};
var ready = false;
var rowRestored = false;

// ------------------------------------------------------------ twelve-tone rows
var MAJ_MIN = [[0, 4, 7], [0, 3, 7]];
var STRICT = MAJ_MIN.concat([[0, 3, 6], [0, 4, 8]]);

function mod12(x) { return ((x % 12) + 12) % 12; }

function isChord(a, b, c) {
    var chords = S.strict ? STRICT : MAJ_MIN;
    var set = [a, b, c].sort(function (x, y) { return x - y; }).join(',');
    var roots = [a, b, c];
    for (var r = 0; r < 3; r++) {
        for (var k = 0; k < chords.length; k++) {
            var t = [mod12(roots[r] + chords[k][0]), mod12(roots[r] + chords[k][1]),
                     mod12(roots[r] + chords[k][2])].sort(function (x, y) { return x - y; }).join(',');
            if (t === set) { return true; }
        }
    }
    return false;
}

function rowOk(row) {
    // no 3 neighbours may form a chord, wrapping around
    for (var i = 0; i < 12; i++) {
        if (isChord(row[i], row[(i + 1) % 12], row[(i + 2) % 12])) { return false; }
    }
    return true;
}

function newRow() {
    var row;
    do {
        row = [];
        for (var i = 0; i < 12; i++) { row.push(i); }
        for (var j = 11; j > 0; j--) {
            var k = Math.floor(Math.random() * (j + 1));
            var t = row[j]; row[j] = row[k]; row[k] = t;
        }
    } while (!rowOk(row));
    var first = row[0];
    for (var n = 0; n < 12; n++) { row[n] = mod12(row[n] - first); }   // starts on 0
    return row;
}

function matrixOf(p) {
    var m = [];
    for (var r = 0; r < 12; r++) {
        m.push([]);
        for (var c = 0; c < 12; c++) { m[r].push(mod12(p[c] - p[r])); }
    }
    return m;
}

function path(m0, form, n) {
    // cells [r, c] for form P/R/I/RI number n, from the untransposed matrix
    var cells = [], i;
    if (form === 'P' || form === 'R') {
        var r = 0;
        for (i = 0; i < 12; i++) { if (m0[i][0] === n) { r = i; } }
        for (i = 0; i < 12; i++) { cells.push([r, i]); }
    } else {
        var c = 0;
        for (i = 0; i < 12; i++) { if (m0[0][i] === n) { c = i; } }
        for (i = 0; i < 12; i++) { cells.push([i, c]); }
    }
    if (form === 'R' || form === 'RI') { cells.reverse(); }
    return cells;
}

var FLIP_DIR = { P: 'R', R: 'P', I: 'RI', RI: 'I' };
var FLIP_MODE = { P: 'I', I: 'P', R: 'RI', RI: 'R' };

// ------------------------------------------------------------ tone clock
var HOURS = [[0, 1, 2], [0, 1, 3], [0, 1, 4], [0, 1, 5], [0, 1, 6], [0, 2, 4],
             [0, 2, 5], [0, 2, 6], [0, 2, 7], [0, 3, 6], [0, 3, 7], [0, 4, 8]];
var fieldCache = {};

function sortedKey(a) { return a.slice().sort(function (x, y) { return x - y; }).join(','); }

function forms(tri) {
    var seen = {}, out = [];
    for (var n = 0; n < 12; n++) {
        for (var s = 1; s >= -1; s -= 2) {
            var f = [mod12(n + s * tri[0]), mod12(n + s * tri[1]), mod12(n + s * tri[2])];
            var k = sortedKey(f);
            if (!seen[k]) { seen[k] = 1; out.push(f); }
        }
    }
    return out;
}

function canon(field) {
    var best = null;
    for (var t = 0; t < 12; t++) {
        var gs = [];
        for (var g = 0; g < field.length; g++) {
            gs.push(sortedKey(field[g].map(function (x) { return mod12(x + t); })));
        }
        var k = gs.sort().join('|');
        if (best === null || k < best) { best = k; }
    }
    return best;
}

function fields(hour) {
    if (fieldCache[hour]) { return fieldCache[hour]; }
    var fs = forms(HOURS[hour - 1]);
    var found = [], seen = {};
    function rec(left, chosen) {
        var keys = Object.keys(left);
        if (keys.length === 0) {
            var k = canon(chosen);
            if (!seen[k]) { seen[k] = 1; found.push(chosen.slice()); }
            return;
        }
        var low = 12;
        for (var i = 0; i < keys.length; i++) { low = Math.min(low, +keys[i]); }
        for (var j = 0; j < fs.length; j++) {
            var f = fs[j];
            if (f.indexOf(low) >= 0 && left[f[0]] && left[f[1]] && left[f[2]]) {
                var next = {};
                for (var q in left) { if (left.hasOwnProperty(q)) { next[q] = 1; } }
                delete next[f[0]]; delete next[f[1]]; delete next[f[2]];
                chosen.push(f);
                rec(next, chosen);
                chosen.pop();
            }
        }
    }
    var all = {};
    for (var n = 0; n < 12; n++) { all[n] = 1; }
    rec(all, []);
    var out = [];
    for (var a = 0; a < found.length; a++) {
        var t = mod12(-found[a][0][0]);
        out.push(found[a].map(function (g) { return g.map(function (x) { return mod12(x + t); }); }));
    }
    fieldCache[hour] = out;
    return out;
}

function variants(hour) { return Math.max(1, fields(hour).length); }

function clockField(hour, variant, transpose) {
    var fl = fields(hour), g, full = true;
    if (fl.length) {
        g = fl[variant % fl.length];
    } else {                              // hour X: three diminished trichords + the rest
        g = [[0, 3, 6], [1, 4, 7], [2, 5, 8], [9, 10, 11]];
        full = false;
    }
    return { groups: g.map(function (grp) { return grp.map(function (x) { return mod12(x + transpose); }); }), full: full };
}

// ------------------------------------------------------------ arpeggiator
function arpOrder(n, picked, d) {
    if (n.length < 2) { return n.slice(); }
    var r;
    switch (d) {
    case 'up': return n.slice();
    case 'down': return n.slice().reverse();
    case 'up-down': return n.concat(n.slice(1, -1).reverse());
    case 'down-up': r = n.slice().reverse(); return r.concat(r.slice(1, -1).reverse());
    case 'up-down+': return n.concat(n.slice().reverse());
    case 'down-up+': return n.slice().reverse().concat(n);
    case 'converge':
        var out = [], lo = 0, hi = n.length - 1;
        while (lo <= hi) {
            out.push(n[lo]);
            if (hi !== lo) { out.push(n[hi]); }
            lo++; hi--;
        }
        return out;
    case 'diverge': return arpOrder(n, picked, 'converge').reverse();
    default: return picked.slice();        // 'as played'
    }
}

// ------------------------------------------------------------ build + output
function build() {
    if (!S.row) { S.row = newRow(); }
    var m0 = matrixOf(S.row);
    var t = S.transpose;
    var items = [], items2 = [], next = [], keys = [], view;
    var i;

    if (S.mode === 2) {                                         // arp
        if (S.arpnotes.length === 0) { S.arpnotes = S.row.slice(0, 3); }
        var picked = S.arpnotes.map(function (p) { return p + t; });
        var lowHigh = picked.slice().sort(function (a, b) { return a - b; });
        items = arpOrder(lowHigh, picked, ARP_DIRS[S.arpdir]);
        if (S.reverse) { items.reverse(); }
        var lo = lowHigh[0], hi = lowHigh[lowHigh.length - 1];
        items2 = items.map(function (p) { return lo + hi - p; });   // upside down
        next = items.slice();
        keys = items.map(mod12);
        view = ['circle', 'ARP', ARP_DIRS[S.arpdir]].concat(['|'], S.arpnotes.map(function (p) { return mod12(p + t); }));
    } else if (S.mode === 0) {                                  // matrix
        var f = FORMS[S.form];
        if (S.reverse) { f = FLIP_DIR[f]; }
        var m = m0.map(function (row) { return row.map(function (x) { return mod12(x + t); }); });
        var cells = path(m0, f, S.num);
        var cells2 = path(m0, FLIP_MODE[f], S.num);
        for (i = 0; i < 12; i++) {
            items.push(m[cells[i][0]][cells[i][1]]);
            items2.push(m[cells2[i][0]][cells2[i][1]]);
            var nc = cells[0][0] === cells[1][0] ? [(cells[i][0] + 1) % 12, cells[i][1]]
                                                 : [cells[i][0], (cells[i][1] + 1) % 12];
            next.push(m[nc[0]][nc[1]]);
            keys.push(cells[i][0] * 12 + cells[i][1]);
        }
        var flat = [];
        for (i = 0; i < 12; i++) { flat = flat.concat(m[i]); }
        view = ['matrix', f + S.num].concat(flat);
    } else {                                                    // tone clock
        var fd = clockField(S.hour, S.field, t);
        var groups = fd.groups;
        var tri = S.triangle % groups.length;
        if (S.play === 0) {
            items = groups[tri].slice();
            next = groups[(tri + 1) % groups.length].slice();
        } else {
            for (i = 0; i < groups.length; i++) { items = items.concat(groups[i]); }
            next = items.slice(3).concat(items.slice(0, 3));
        }
        if (S.reverse) { items.reverse(); next.reverse(); }
        items2 = items.slice().reverse();
        keys = items.slice();
        view = ['circle', ROMAN[S.hour - 1], fd.full ? ('field ' + (S.field % variants(S.hour) + 1) + '/' + variants(S.hour)) : 'no 12-tone field'];
        for (i = 0; i < groups.length; i++) { view = view.concat(['|'], groups[i]); }
    }

    // MIDI pitches per step and voice. Live: C3 = 60, so base = 12 * (octave + 2).
    var n = items.length;
    var base = 12 * (S.octave + 2);
    outlet(0, 'clear');
    for (i = 0; i < n; i++) {
        var line = ['store', i, clampNote(base + items[i])];
        for (var v = 2; v <= VOICES; v++) {
            var src = VSRC[S.vsrc[v]], pc;
            if (src === 'mirror') { pc = items2[i]; }
            else if (src === 'canon') { pc = items[(i + S.shift) % n]; }
            else if (src === 'next') { pc = next[i % next.length]; }
            else if (src === 'unison') { pc = items[i]; }
            else { line.push(-1); continue; }
            line.push(clampNote(base + pc + S.vtrans[v]));
        }
        outlet(0, line);
    }
    outlet(1, 'length', n);
    outlet(2, 'keys', keys);
    outlet(2, view);
    outlet(4, 'set', status());
}

var ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];

function clampNote(x) { return Math.max(0, Math.min(127, x)); }

function status() {
    if (S.mode === 0) { return 'Matrix ' + FORMS[S.form] + S.num + '  row ' + S.row.map(function (p) { return NAMES[p]; }).join(' '); }
    if (S.mode === 1) { return 'Tone clock, hour ' + ROMAN[S.hour - 1]; }
    return 'Arp ' + ARP_DIRS[S.arpdir] + ': ' + S.arpnotes.map(function (p) { return NAMES[p]; }).join(' ') + '  (click the circle to pick notes)';
}

function store() {
    outlet(3, ['row'].concat(S.row));
    outlet(3, ['arpnotes'].concat(S.arpnotes.length ? S.arpnotes : [-1]));
}

function update() { if (ready) { build(); } }

// ------------------------------------------------------------ inlet messages
function clampInt(x, lo, hi) { x = Math.floor(x); return Math.max(lo, Math.min(hi, x)); }

function mode(i) { S.mode = clampInt(i, 0, 2); update(); }
function form(i) { S.form = clampInt(i, 0, 3); update(); }
function num(i) { S.num = clampInt(i, 0, 11); update(); }
function transpose(i) { S.transpose = clampInt(i, 0, 11); update(); }
function octave(i) { S.octave = clampInt(i, -2, 8); update(); }
function reverse(i) { S.reverse = i ? 1 : 0; update(); }
function strict(i) { S.strict = i ? 1 : 0; }
function hour(i) { S.hour = clampInt(i, 1, 12); S.field = 0; update(); }
function field(i) { S.field = clampInt(i, 0, 99); update(); }
function play(i) { S.play = i ? 1 : 0; update(); }
function triangle(i) { S.triangle = clampInt(i, 0, 3); update(); }
function arpdir(i) { S.arpdir = clampInt(i, 0, ARP_DIRS.length - 1); update(); }
function shift(i) { S.shift = clampInt(i, 1, 11); update(); }
function vsrc(v, i) { if (v >= 2 && v <= VOICES) { S.vsrc[v] = clampInt(i, 0, VSRC.length - 1); update(); } }
function vtrans(v, i) { if (v >= 2 && v <= VOICES) { S.vtrans[v] = clampInt(i, -36, 36); update(); } }

function newrow() { S.row = newRow(); store(); update(); }

function arpnote(pc) {
    pc = mod12(Math.floor(pc) - S.transpose);              // the circle shows transposed notes
    var k = S.arpnotes.indexOf(pc);
    if (k >= 0) { if (S.arpnotes.length > 1) { S.arpnotes.splice(k, 1); } }
    else { S.arpnotes.push(pc); }
    store(); update();
}

function arpclear() { S.arpnotes = []; store(); update(); }

function row() {
    var a = arrayfromargs(arguments).map(function (x) { return Math.floor(x); });
    if (a.length === 12 && sortedKey(a) === '0,1,2,3,4,5,6,7,8,9,10,11') {
        S.row = a; rowRestored = true; update();
    }
}

function arpnotes() {
    var a = arrayfromargs(arguments).map(function (x) { return Math.floor(x); })
        .filter(function (x) { return x >= 0 && x < 12; });
    S.arpnotes = a; update();
}

function anything() { post('seri.js: unknown message ' + messagename + '\n'); }

function ready_() {
    ready = true;
    if (!S.row) { S.row = newRow(); }
    store();
    build();
}

// [live.thisdevice] sends bang when the device is loaded and its stored values are in
function bang() { ready_(); }
function loadbang() { if (!S.row) { S.row = newRow(); } }
