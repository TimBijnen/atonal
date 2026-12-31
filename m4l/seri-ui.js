// seri-ui.js - Seri display for Max for Live, in a [jsui] object.
//
// Shows the 12x12 matrix (matrix mode) or the circle of 12 notes (tone clock
// and arp mode), and highlights the note that is playing.
// In arp mode, click a note on the circle to add or remove it.
//
// Messages (from seri.js and the step counter):
//   matrix <name> <144 pitch classes>
//   circle <title> <subtitle> | <group 1 notes> | <group 2 notes> ...
//   keys <k0 k1 ...>   what to highlight on each step (matrix: r*12+c, circle: pitch class)
//   step i             the step that is playing now
// Outlet 0: arpnote <pc>  (to seri.js)

mgraphics.init();
mgraphics.relative_coords = 0;
mgraphics.autofill = 0;

outlets = 1;

var NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];
var GROUP = [[0.31, 0.63, 1], [1, 0.43, 0.43], [0.43, 0.86, 0.51], [0.86, 0.51, 1]];
var BG = [0.04, 0.05, 0.06], CELL = [0.11, 0.13, 0.16], TXT = [0.86, 0.88, 0.9];
var LINE = [0.12, 0.27, 0.55], NOW = [1, 0.67, 0], DIM = [0.47, 0.5, 0.55];

var view = 'none', title = '', sub = '', cells = [], groups = [], stepKeys = [], cur = -1;

function matrix() {
    var a = arrayfromargs(arguments);
    view = 'matrix'; title = a[0]; cells = a.slice(1);
    mgraphics.redraw();
}

function circle() {
    var a = arrayfromargs(arguments);
    view = 'circle'; title = String(a[0]); sub = String(a[1]);
    groups = [];
    var g = null;
    for (var i = 2; i < a.length; i++) {
        if (a[i] === '|') { g = []; groups.push(g); }
        else if (g) { g.push(a[i]); }
    }
    mgraphics.redraw();
}

function keys() { stepKeys = arrayfromargs(arguments); mgraphics.redraw(); }

function step(i) { cur = i; mgraphics.redraw(); }
function msg_int(i) { step(i); }

function setc(c) { mgraphics.set_source_rgb(c[0], c[1], c[2]); }

function text(s, x, y, size, c, center) {
    mgraphics.select_font_face('Arial');
    mgraphics.set_font_size(size);
    var m = mgraphics.text_measure(s);
    setc(c);
    mgraphics.move_to(center ? x - m[0] / 2 : x, y + size * 0.35);
    mgraphics.show_text(s);
}

function geometry() {
    var w = box.rect[2] - box.rect[0], h = box.rect[3] - box.rect[1];
    return { w: w, h: h };
}

function nowKey() { return (cur >= 0 && cur < stepKeys.length) ? stepKeys[cur] : -1; }

function paint() {
    var g = geometry();
    setc(BG); mgraphics.rectangle(0, 0, g.w, g.h); mgraphics.fill();
    if (view === 'matrix') { paintMatrix(g); }
    else if (view === 'circle') { paintCircle(g); }
}

function lineCells() {
    // which cells belong to the line being played (from the keys)
    var s = {};
    for (var i = 0; i < stepKeys.length; i++) { s[stepKeys[i]] = 1; }
    return s;
}

function paintMatrix(g) {
    var size = Math.min(g.w, g.h - 16), cs = size / 12, ox = (g.w - size) / 2, oy = 16;
    text(title, 4, 7, 11, TXT, false);
    var inLine = lineCells(), now = nowKey();
    for (var r = 0; r < 12; r++) {
        for (var c = 0; c < 12; c++) {
            var k = r * 12 + c;
            var col = (k === now) ? NOW : (inLine[k] ? LINE : CELL);
            setc(col);
            mgraphics.rectangle(ox + c * cs + 0.5, oy + r * cs + 0.5, cs - 1, cs - 1);
            mgraphics.fill();
            text(NAMES[cells[k]], ox + c * cs + cs / 2, oy + r * cs + cs / 2, cs * 0.42,
                 k === now ? BG : TXT, true);
        }
    }
}

function pos(pc, g) {
    var cx = g.w / 2, cy = g.h / 2 + 6, rad = Math.min(g.w, g.h - 12) / 2 - 16;
    var a = pc * Math.PI / 6;
    return [cx + rad * Math.sin(a), cy - rad * Math.cos(a)];
}

function dotRadius(g) { return Math.max(7, Math.min(g.w, g.h) / 18); }

function paintCircle(g) {
    var groupOf = {}, i, j;
    for (i = 0; i < groups.length; i++) {
        for (j = 0; j < groups[i].length; j++) { groupOf[groups[i][j]] = i; }
    }
    // chord shapes
    for (i = 0; i < groups.length; i++) {
        var gr = groups[i];
        if (gr.length < 2) { continue; }
        setc(GROUP[i % 4]);
        mgraphics.set_line_width(2);
        var p0 = pos(gr[0], g);
        mgraphics.move_to(p0[0], p0[1]);
        for (j = 1; j < gr.length; j++) { var p = pos(gr[j], g); mgraphics.line_to(p[0], p[1]); }
        mgraphics.close_path();
        mgraphics.stroke();
    }
    var now = nowKey(), r = dotRadius(g);
    for (var pc = 0; pc < 12; pc++) {
        var q = pos(pc, g);
        var col = (pc === now) ? NOW : (groupOf.hasOwnProperty(pc) ? GROUP[groupOf[pc] % 4] : CELL);
        setc(col);
        mgraphics.ellipse(q[0] - r, q[1] - r, 2 * r, 2 * r);
        mgraphics.fill();
        text(NAMES[pc], q[0], q[1], r * 0.95, groupOf.hasOwnProperty(pc) || pc === now ? BG : DIM, true);
    }
    text(title, g.w / 2, g.h / 2, Math.min(g.w, g.h) / 7, TXT, true);
    text(sub, g.w / 2, g.h / 2 + Math.min(g.w, g.h) / 9, 10, DIM, true);
}

function onclick(x, y) {
    if (view !== 'circle' || title !== 'ARP') { return; }
    var g = geometry(), r = dotRadius(g);
    for (var pc = 0; pc < 12; pc++) {
        var q = pos(pc, g);
        if ((x - q[0]) * (x - q[0]) + (y - q[1]) * (y - q[1]) <= r * r * 1.6) {
            outlet(0, 'arpnote', pc);
            return;
        }
    }
}
onclick.local = 1;
