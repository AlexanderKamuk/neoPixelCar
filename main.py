#BLINK is a pico test, uncomment to test if pico works, comment again after end test, to not make infinite loop
#import BLINK
from machine import Pin, ADC
import time, neopixel

#neopixel
num_of_leds = 60
np = neopixel.NeoPixel(Pin(3), num_of_leds)

#joystick
x = ADC(26)
y = ADC(27)

#rgb initial values:



def readJoyStick():
    return x.read_u16(), y.read_u16()

def JoyStickColorControl():
    x_val, y_val = readJoyStick()

    r = x_val // 256
    g = y_val // 256
    b = 0

    if r > 170 or g > 170:
        b += 1
    
    print("x = ", r, "y = ", g, "knap = ", b)

    for i in range(num_of_leds):
        np[i] = (r, g, b)
    np.write()

while True:
    JoyStickColorControl()
    time.sleep(0.5)
