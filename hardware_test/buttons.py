from gpiozero import Button
from signal import pause

button_a = Button(23, pull_up=True, bounce_time=0.05)
button_b = Button(24, pull_up=True, bounce_time=0.05)

button_a.when_pressed = lambda: print("button_a")
button_b.when_pressed = lambda: print("button_b")

pause()