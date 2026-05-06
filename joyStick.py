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
r = 0;
g = 0;
b = 0;
while True:
    x_val, y_val = readJoyStick()

    red = x_val // 256
    green = y_val // 256

    if red > 180 and red < 195:
        r += 2
    if red > 150 and red < 180:
        r += 1
    
    if green > 180 and green < 195:
        g += 2
    if green > 150 and green < 180:
        g += 1
    
    if red < 120 and red > 100:
        b += 1
    if red < 100:
        b += 2
    if green < 120 and green > 100:
        r -= 1
        g -= 1
        b -= 1
    if green < 100:
        r -= 4
        g -= 4
        b -= 4
    if r < 0:
        r = 0
    if g < 0:
        g = 0
    if b < 0:
        b = 0
    if red == 255:
        r = 0
        g = 0
        b = 0
    

    print("xval = ", red, "yval = ", green)
    print("r = ", r, "g = ", g, "b = ", b)

    for i in range(num_of_leds):
        np[i] = (r, g, b)
    np.write()
    time.sleep(0.1)