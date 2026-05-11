#BLINK is a pico test, uncomment to test if pico works, comment again after end test, to not make infinite loop
#import BLINK
from machine import Pin
import time, joyStick, RGB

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
        print("mode: ", mode)

    if mode == 1:
        joyStick.colorControl()
    
    if mode == 2:
        RGB.rgbBlink()
        print("mode: ", mode)
    
    if mode == 3:
        RGB.R()
        print("mode: ", mode)
    
    if mode == 4:
        RGB.G()
        print("mode: ", mode)
    
    if mode == 5: 
        RGB.B()
        print("mode: ", mode)

    if mode >= 6:
        mode = 0
        print("mode = ", mode)
    
    time.sleep(0.1)



