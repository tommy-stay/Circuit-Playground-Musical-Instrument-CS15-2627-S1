import time
from adafruit_circuitplayground.express import cpx

NOTES = [
    ("A1", 523, (255, 0, 0)),
    ("A2", 587, (255, 80, 0)),
    ("A3", 659, (255, 255, 0)),
    ("A4", 699, (0, 255, 0)),
    ("A5", 784, (0, 255, 255)),
    ("A6", 880, (0, 0, 255)),
    ("A7", 988, (160, 0, 255)),
]

cpx.pixels.brightness = 0.3
cpx.pixels.fill((0, 0, 0))

last_pad = None

while True:
    touched = None

    for pad_name, frequency, color in NOTES:
        if getattr(cpx, "touch_" + pad_name):
            touched = (pad_name, frequency, color)
            break

    if touched is not None:
        pad_name, frequency, color = touched

        if pad_name != last_pad:
            cpx.pixels.fill(color)
            cpx.play_tone(frequency, 0.4)
            cpx.pixels.fill((0, 0, 0))
            last_pad = pad_name
    else:
        last_pad = None

    time.sleep(0.02)