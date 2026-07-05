import time
import board
import neopixel
import logging

logger = logging.getLogger(__name__)


# LED strip config
PIXEL_PIN = board.D12   # GPIO12
NUM_PIXELS = 2          # change to your strip length

running = False

pixels = None
config = None

def init_ws2812b(cfg):
    global pixels
    global config
    config = cfg

    pixels = neopixel.NeoPixel(
        PIXEL_PIN,
        NUM_PIXELS,
        brightness=config.eyes.brightness,
        auto_write=False,
        pixel_order=neopixel.RGB
    )

def color_wipe(color, wait):
    for i in range(NUM_PIXELS):
        pixels[i] = color
        pixels.show()
        time.sleep(wait)

def red():
    for i in range(NUM_PIXELS):
        
        pixels[i] = (255, 0, 0)
        pixels.show()
        time.sleep(config.eyes.wait_time)


def start_fast_wipe():
    start_rgb_wipe(config.eyes.wait_time)

def start_slow_wipe():
    start_rgb_wipe(config.eyes.wait_time * 100)


def start_rgb_wipe(interval):
    global running
    
    running = True
    while running:
        color_wipe((255, 0, 0), interval)  # red
        color_wipe((0, 255, 0), interval)  # green
        color_wipe((0, 0, 255), interval)  # blue
    leds_off(config.eyes.recovery_time)
    logger.debug("wipe stopped")

def stop_rgb_wipe():
    global running
    running = False

def leds_off(interval):
    pixels.fill((0, 0, 0))
    pixels.show()
    logger.debug("leds off")
    time.sleep(interval)

def blink(interval):
    leds_off(interval)
    red()
