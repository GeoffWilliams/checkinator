import RPi.GPIO as GPIO
import time

BUZZER_PIN = 14  # GPIO14 (pin 8)

GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

# Start PWM at 1kHz
pwm = GPIO.PWM(BUZZER_PIN, 1000)
pwm.start(70)  # 50% duty cycle

try:
    while True:
        # Sweep frequency up (annoying rising tone)
        # for freq in range(1000, 2000, 3000):
            pwm.ChangeFrequency(2000)
            time.sleep(0.01)

        # # Sweep frequency down (even worse)
        # for freq in range(5000, 500, -50):
        #     pwm.ChangeFrequency(freq)
        #     time.sleep(0.01)

except KeyboardInterrupt:
    pass

pwm.stop()
GPIO.cleanup()