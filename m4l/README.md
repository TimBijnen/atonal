# Seri for Max for Live

Seri as a MIDI Effect in Ableton Live: the same twelve-tone matrix, tone clock and arpeggiator as the hardware module, with up to four voices. A second device, **Seri Receiver**, plays one of those voices on any other track, so each voice can drive its own instrument.

Status: written and checked outside Max (the JavaScript is tested in Node), but not yet opened in Max or Live. Expect a fix or two on the first run; see [First run](#first-run).

## Files

| File | What it is |
|---|---|
| `seri.js` | The musical logic (rows, matrix, tone clock, arpeggiator, voices). Runs in a `[js]` object. |
| `seri-ui.js` | The display: matrix or circle, current step highlighted, click notes in arp mode. Runs in a `[jsui]` object. |
| `Seri.maxpat` | The Seri device patch. |
| `Seri Receiver.maxpat` | The receiver device patch. |
| `build_patches.py` | Generates both `.maxpat` files. Change the layout here, then run `python3 build_patches.py`. |

Uses the classic `js` object (ES5), so it works in older Max versions too.

## Install

1. In Live, drag **Max MIDI Effect** (Max for Live > Max MIDI Effect) onto a MIDI track that has an instrument.
2. Click the edit button on the device. Max opens the device editor.
3. In Max, open `Seri.maxpat` (File > Open), select all (Cmd/Ctrl+A), copy, switch to the device editor window, delete what is there, paste.
4. Save the device as `Seri.amxd` in a folder of its own, for example `User Library/Presets/MIDI Effects/Max MIDI Effect/Seri/`.
5. Copy `seri.js` and `seri-ui.js` into that same folder.
6. Close the editor. Optional, once everything works: in the editor click **Freeze Device**, so the `.js` files travel inside the `.amxd`.

Do the same with `Seri Receiver.maxpat` → `Seri Receiver.amxd` (same folder is fine).

## Use

- **Seri track:** Seri plays voice 1 on its own track (setting *This track*: `voice 1`, `all`, or `none`). In `all`, voice N goes out on MIDI channel N.
- **More instruments:** put **Seri Receiver** in front of an instrument on another track and choose a voice (1 to 4). It plays that voice, with its own octave shift and MIDI channel. Several receivers can listen to the same voice.
- **Clock:** follows Live's transport. *Rate* sets the step length (1/4 to 1/32), *Gate %* the note length as a share of a step. Starting the transport starts at step 1.
- **Modes:** *Matrix* (form, row number, *New row*), *Clock* (hour, field, play one triangle or the whole field), *Arp* (click notes on the circle to add or remove them, choose a direction).
- **Voices 2 to 4:** `off`, `mirror` (inversion / upside down), `canon` (the main line, *Canon shift* steps ahead), `next` (next row, next triangle), `unison`. Each has its own semitone offset.
- **Saved with the Live Set:** all controls, the 12-tone row and the arp notes.

## How the timing works

Max's `js` object runs in the low-priority thread, so its timing wobbles. Seri therefore never plays notes from JavaScript. `seri.js` writes the whole pattern into a `[coll]`, one line per step with one MIDI pitch per voice. The step counter, `[coll]` and `[makenote]` run on Max's scheduler, so the notes are as tight as Live's own clock. Same idea as the hardware engine: prepare in advance, play from a table.

## First run

Things to check, most likely first:

1. **Max console** (Window > Max Console) for red errors. A `js: can't find file` means the `.js` files are not next to the `.amxd`.
2. **Display:** the circle or matrix should appear right away. If the box stays empty, check the console for `seri-ui.js` errors.
3. **Transport:** press play in Live. The highlight should move and notes should come out. If nothing moves, the `plugsync~` play/stop detection is the suspect: check that its first outlet sends 1 on play and 0 on stop.
4. **Receiver:** on another track, choose voice 1. It should double Seri's notes.
5. **Save and reopen the Live Set:** the row and the arp notes should come back.

Tell me what the console says and I will fix it.

## Known limits

- One Seri per Live Set: the receivers listen to global names (`seri_v1` to `seri_v4`), so two Seri devices would mix. An ID setting can fix that later.
- No external CV yet; with a CV interface (e.g. CV Tools or an Expert Sleepers module) the MIDI voices can go to the rack.
