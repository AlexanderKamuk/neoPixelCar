#BLINK is a pico test, uncomment to test if pico works, comment again after end test, to not make infinite loop
#import BLINK
from machine import Pin
import time, joyStick

mode = 0

#button
button = Pin(14, Pin.IN, Pin.PULL_UP)


while True:
    if button.value() == 0:
        time.sleep(0.1)
    if button.value() == 0:
        mode += 1
        print("mode = ", mode)

        while button.value() == 0:
            pass
    
    if mode == 0:
        joyStick.stop()

    if mode == 1:
        joyStick.colorControl()
        time.sleep(0.1)
    
    if mode >= 2:
        mode = 0
        print("mode = ", mode)



