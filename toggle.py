from machine import Pin
import time

# Defines LED and button
led1 = Pin(20, Pin.OUT)
sw5 = Pin(22, Pin.IN, Pin.PULL_DOWN)
led1.value(0)

# The main loop
last_state = 0
led_state = 0
debounce_time = 0.2

while True:
    current_state = sw5.value()

    if current_state == 1 and last_state == 0:
        time.sleep(debounce_time)
        if sw5.value() == 1:
            led_state = not led_state
            led1.value(led_state)
            print("LED toggled:", led_state)

    # Update last_state after release
    last_state = current_state

    time.sleep(0.01)  # Small delay to prevent over-polling

