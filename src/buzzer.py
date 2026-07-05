import RPi.GPIO as GPIO
import time
import random
import logging

from settings import get_config

BUZZER_PIN = 14

running = False
logger = logging.getLogger(__name__)


GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER_PIN, GPIO.OUT)


def start_buzzer_slow():
    start_buzzer(100)

def start_buzzer_fast():
    start_buzzer(1)


def start_buzzer(scale):
    global running
    
    pwm = GPIO.PWM(BUZZER_PIN, 1000)
    pwm.start(50)

    running = True

    if not get_config().buzzer.enabled:
        logger.warn("buzzer disabled in config file")
        return

    while running:
        freq = random.randint(200, 8000)
        pwm.ChangeFrequency(freq)
        time.sleep(random.uniform(0.01, 0.2) * scale)

    
    pwm.stop()
    # do not "cleanup" - it will kill the LEDs
    # GPIO.cleanup()

def stop_buzzer():
    global running

    running = False


