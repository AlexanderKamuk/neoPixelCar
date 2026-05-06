#BLINK is a pico test, uncomment to test if pico works, comment again after end test, to not make infinite loop
#import BLINK
import time, joyStick

mode = 0


while True:
    if mode == 1:
        joyStick.colorControl()
        time.sleep(0.1)



