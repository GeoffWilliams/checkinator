import time
import board
import neopixel

# LED strip config
PIXEL_PIN = board.D12   # GPIO12
NUM_PIXELS = 2          # change to your strip length

pixels = neopixel.NeoPixel(
    PIXEL_PIN,
    NUM_PIXELS,
    brightness=0.5,
    auto_write=False
)

def color_wipe(color, wait):
    for i in range(NUM_PIXELS):
        pixels[i] = color
        pixels.show()
        time.sleep(wait)

try:
    while True:
        #print("working")
        color_wipe((255, 0, 0), 0.05)  # red
        color_wipe((0, 255, 0), 0.05)  # green
        color_wipe((0, 0, 255), 0.05)  # blue

except KeyboardInterrupt:
    pixels.fill((0, 0, 0))
    pixels.show()