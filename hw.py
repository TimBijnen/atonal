# hw.py - panel inputs (encoder, button, toggles) and the output pins + DAC setup.
# Clock, reset, DAC writes and gate timing live in engine.py (core 1).
from machine import Pin, I2C
import machine
import time
import config


class Encoder:
    # quadrature table: (old state << 2 | new state) -> -1, 0, +1
    _T = (0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0)

    def __init__(self, a, b):
        self.a = Pin(a, Pin.IN, Pin.PULL_UP)
        self.b = Pin(b, Pin.IN, Pin.PULL_UP)
        self.state = (self.a.value() << 1) | self.b.value()
        self.acc = 0
        for p in (self.a, self.b):
            p.irq(self._irq, Pin.IRQ_RISING | Pin.IRQ_FALLING)

    def _irq(self, _):
        s = (self.a.value() << 1) | self.b.value()
        self.acc += self._T[(self.state << 2) | s]
        self.state = s

    def delta(self):
        """Clicks turned since the last call (+ = clockwise)."""
        irq = machine.disable_irq()
        steps = config.ENC_STEPS
        d = int(self.acc / steps)
        self.acc -= d * steps
        machine.enable_irq(irq)
        return -d if config.ENC_REVERSE else d


class Button:
    """Encoder push. poll() returns 'click', 'long' (held 0.7 s) or None."""

    def __init__(self, pin):
        self.p = Pin(pin, Pin.IN, Pin.PULL_UP)
        self.down = False
        self.t = time.ticks_ms()
        self.long_sent = False

    def poll(self):
        now = time.ticks_ms()
        pressed = self.p.value() == 0
        if time.ticks_diff(now, self.t) < 30:          # debounce
            return None
        if pressed and not self.down:
            self.down, self.t, self.long_sent = True, now, False
        elif pressed and self.down and not self.long_sent and time.ticks_diff(now, self.t) > 700:
            self.long_sent = True
            return 'long'
        elif not pressed and self.down:
            self.down, self.t = False, now
            if not self.long_sent:
                return 'click'
        return None


class Toggle:
    """Panel toggle to GND. flipped() is True when the switch closes."""

    def __init__(self, pin):
        self.p = Pin(pin, Pin.IN, Pin.PULL_UP)

    def flipped(self):
        return self.p.value() == 0


class Outputs:
    def __init__(self):
        self.gate = Pin(config.PIN_GATE, Pin.OUT)
        self.gate2 = Pin(config.PIN_GATE2, Pin.OUT)
        self.trig = Pin(config.PIN_TRIG, Pin.OUT)
        self.end = Pin(config.PIN_END, Pin.OUT)
        self.led = Pin('LED', Pin.OUT)              # on-board LED blinks per note
        for p in (self.gate, self.gate2, self.trig, self.end):
            self.set(p, False)
        self.i2c = I2C(0, sda=Pin(config.PIN_SDA), scl=Pin(config.PIN_SCL), freq=400000)
        try:
            found = self.i2c.scan()
        except OSError:
            found = []
        self.dac_ok = bool(config.DAC_TYPE) and config.DAC_ADDR in found
        if config.DAC_TYPE == 'MCP4728':            # second voice = channel B of the same chip
            self.dac2_ok = self.dac_ok
        else:
            self.dac2_ok = bool(config.DAC_TYPE) and config.DAC2_ADDR is not None \
                and config.DAC2_ADDR in found

    def set(self, pin, on):
        pin.value((not on) if config.INVERT_OUTPUTS else on)

    def addr(self, voice):
        """I2C address of the DAC for voice 0 or 1."""
        if config.DAC_TYPE == 'MCP4728' or voice == 0:
            return config.DAC_ADDR
        return config.DAC2_ADDR

    def payload(self, semis, voice=0):
        """Ready-made DAC bytes for a pitch (semitones above 0V), or None
        when that DAC is missing. The engine sends these as they are."""
        ok = self.dac_ok if voice == 0 else self.dac2_ok
        if not ok:
            return None
        code = int(round(semis / 12 / config.GAIN / config.DAC_VREF * 4095))
        code = max(0, min(4095, code))
        if config.DAC_TYPE == 'MCP4728':
            # channel A or B, internal 2.048 V reference, gain 1
            return bytes([0x58 | (voice << 1), 0x80 | (code >> 8), code & 0xFF])
        return bytes([(code >> 8) & 0x0F, code & 0xFF])
