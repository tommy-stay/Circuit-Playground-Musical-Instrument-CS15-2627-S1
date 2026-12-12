import time
from adafruit_circuitplayground.express import cpx

notes = [
    ("A1", "C", 523, (255, 0, 0)),
    ("A2", "D", 587, (255, 80, 0)),
    ("A3", "E", 659, (255, 255, 0)),
    ("A4", "F", 699, (0, 255, 0)),
    ("A5", "G", 784, (0, 255, 255)),
    ("A6", "A", 880, (0, 0, 255)),
    ("A7", "B", 988, (160, 0, 255)),
]

cpx.pixels.brightness = 0.3
cpx.pixels.fill((0, 0, 0))
cpx.red_led = False

recording = False
recorded = []
last_pad = None
last_a = False
last_b = False


def play_note(index):
    pad_name, note_name, frequency, color = notes[index]
    cpx.pixels.fill(color)
    cpx.play_tone(frequency, 0.4)
    cpx.pixels.fill((0, 0, 0))


def play_recording():
    cpx.pixels.fill((0, 0, 0))
    cpx.pixels[0] = (0, 255, 0)

    for index in recorded:
        pad_name, note_name, frequency, color = notes[index]

        for pixel in range(1, 10):
            cpx.pixels[pixel] = color

        cpx.play_tone(frequency, 0.4)

        for pixel in range(1, 10):
            cpx.pixels[pixel] = (0, 0, 0)

        cpx.pixels[0] = (0, 255, 0)

    cpx.pixels.fill((0, 0, 0))


while True:
    button_a = cpx.button_a
    button_b = cpx.button_b

    if button_a and not last_a:
        if recording:
            recording = False
            cpx.red_led = False
        else:
            recorded = []
            recording = True
            cpx.red_led = True

    if button_b and not last_b:
        if not recording and len(recorded) > 0:
            play_recording()

    last_a = button_a
    last_b = button_b

    touched = None

    for index, note in enumerate(notes):
        if getattr(cpx, "touch_" + note[0]):
            touched = index
            break

    if touched is not None:
        if touched != last_pad:
            play_note(touched)

            if recording:
                recorded.append(touched)

        last_pad = touched
    else:
        last_pad = None

    time.sleep(0.02)