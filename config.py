# config.py - hardware settings. Change these to match your build.

# DAC: 'MCP4725' (breadboard prototype), 'MCP4728' (PCB) or None (no DAC yet).
# If the DAC is not found on I2C, the module still runs (screen only).
DAC_TYPE = 'MCP4725'
DAC_ADDR = 0x60            # voice 1. MCP4725 is sometimes 0x62: check with i2c.scan()
DAC2_ADDR = 0x61           # voice 2 (second MCP4725 with the ADDR joint moved).
                           # Use 0x63 if voice 1 is 0x62. None = one voice only.

# Reference voltage of the DAC and gain of the op-amp stage.
# MCP4725 powered from 3V3: 3.3   |   MCP4728 internal reference: 2.048
DAC_VREF = 3.3
GAIN = 2.5                 # trim RV1 so the octaves are in tune

# Output stages: the transistor stage inverts (Pico pin high = jack low): True.
# The op-amp output stage does not invert: False.
INVERT_OUTPUTS = True
TRIG_MS = 10               # length of the TRIG and END pulses

# Timing engine on the second core (core 1): clock, DAC and gates run there,
# so screen drawing never delays a note. Set False only for debugging; then
# everything runs on one core and slow redraws can delay notes again.
# Note: only the engine may use I2C0 (the DAC bus). Read other I2C chips
# (e.g. the ADS1115 later) on I2C1 (GP26/GP27) from core 0.
ENGINE_CORE1 = True

# Clock source at the very first power-up (after that the saved choice is
# used, see SAVE_STATE): 'ext' (CLOCK IN), 'int' (internal
# tempo) or 'demo' (internal tempo that also changes rows by itself).
START_CLOCK = 'ext'

# Remember the user's settings (row, mode, hour, octave, tempo, voice 2, ...)
# in /state.json and load them at power-up. Saved SAVE_DELAY_MS after the last
# knob turn or button press. Delete state.json to go back to the defaults.
SAVE_STATE = True
SAVE_DELAY_MS = 3000

# Trigger inputs. A cable in TRIG IN 1 / TRIG IN 2 takes that voice over
# (voice 2 then plays the next row / next triangle). How the module knows a
# cable is in:
#   PIN_PROBE = None   no switched jacks: the first trigger takes the voice
#                      over; when triggers stop it lets go again, after
#                      TRIG_AUTO_MS or 3x the time between the last two
#                      triggers, whichever is longer.
#   PIN_PROBE = 1      switched jacks (Thonkiconn PJ398SM) with the normal lug
#                      of each trigger jack via 1k to GP1: real plug detection.
PIN_PROBE = None
TRIG_AUTO_MS = 4000

# Input stage: diode clamps (breadboard) = False. Transistor inputs (PCB,
# they invert) = True; then the pins use the external 10k pull-up.
INVERT_INPUTS = False

# Encoder: most EC11 / KY-040 give 4 steps per click. If one click moves
# two items, set 2. If turning right goes the wrong way, set ENC_REVERSE.
ENC_STEPS = 4
ENC_REVERSE = False

# Pins (GPIO numbers, see the schematic)
PIN_CLOCK_IN = 16          # CLOCK IN: master clock (Clock = ext). None = not built
PIN_CLOCK_OUT = 15         # CLOCK OUT: copy of the master clock. None = not built
PIN_TRIG1_IN = 2           # TRIG IN 1: takes voice 1 over when a cable is in
PIN_TRIG2_IN = 0           # TRIG IN 2: takes voice 2 over (next row / next triangle)
PIN_RST_IN = 3
PIN_SDA = 4
PIN_SCL = 5
PIN_SW_DIR = 6
PIN_SW_MODE = 7
PIN_ENC_SW = 8
PIN_GATE = 10
PIN_GATE2 = 9              # gate of voice 2
PIN_TRIG = 11
PIN_END = 12
PIN_ENC_A = 13
PIN_ENC_B = 14
