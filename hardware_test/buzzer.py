import RPi.GPIO as GPIO
import time
import random

BUZZER_PIN = 14

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

pwm = GPIO.PWM(BUZZER_PIN, 1000)
pwm.start(50)

try:
    while True:
        freq = random.randint(200, 8000)
        pwm.ChangeFrequency(freq)
        time.sleep(random.uniform(0.01, 0.2))

except KeyboardInterrupt:
    pass

pwm.stop()
GPIO.cleanup()