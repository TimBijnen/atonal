# TODO

## Hardware

### Plug detection on TRIG IN 1 and TRIG IN 2
The firmware already supports it; it is switched off until the hardware is there.

1. Use switched jacks (Thonkiconn PJ398SM, lugs T, TN, S) for TRIG IN 1 and TRIG IN 2.
2. Connect the TN lug of each of those two jacks through its own 1k resistor to GP1 (Pico pin 2).
3. Leave TN unconnected on CLOCK IN and RESET, so the probe pulse never reaches them.
4. Set `PIN_PROBE = 1` in `config.py`.

Test: the status line shows `T2` as soon as a cable goes into TRIG IN 2, before any trigger arrives, and drops it when the cable comes out.

Works with the diode-clamp inputs of the breadboard and with the transistor inputs of the PCB (then also `INVERT_INPUTS = True`).

## Firmware (for the PCB, rev B)

- Octave menu from −3 to +5 for the −3V to +5.25V CV range.
- Two-point calibration per voice in `config.py` instead of `GAIN`.
