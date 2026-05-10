#BLINK is a pico test, uncomment to test if pico works, comment again after end test, to not make infinite loop
#import BLINK
from machine import Pin, ADC
import time, neopixel

#neopixel
num_of_leds = 60

npStrips = [
    neopixel.NeoPixel(Pin(3), num_of_leds),
    neopixel.NeoPixel(Pin(12), num_of_leds),
    neopixel.NeoPixel(Pin(19), num_of_leds),
    neopixel.NeoPixel(Pin(28), num_of_leds)
] 

#joystick
x = ADC(26)
y = ADC(27)

#rgb initial values:
r = 0
g = 0
b = 0


def readJoyStick():
    return x.read_u16(), y.read_u16()

def stop():
    global r, g, b
    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (0, 0, 0)
        strip.write()
 

def colorControl():
    global r, g, b

    x_val, y_val = readJoyStick()

    red = x_val // 256
    green = y_val // 256

    #red
    if red > 180 and red < 195:
        r += 2
    if red > 150 and red < 180:
        r += 1
    
    #greem
    if green > 180 and green < 195:
        g += 2
    if green > 150 and green < 180:
        g += 1
    
    #blue
    if red < 120 and red > 100:
        b += 1
    if red < 100:
        b += 2
    
    #fade out
    if green < 120 and green > 100:
        r -= 1
        g -= 1
        b -= 1
    if green < 100:
        r -= 2
        g -= 2
        b -= 2
    
    #safe for r, g, b to not go under 0
    if r < 0:
        r = 0
    if g < 0:
        g = 0
    if b < 0:
        b = 0
    
    #limit for r, g, b
    if r > 255:
        r = 255
    if g > 255:
        g = 255
    if b > 255:
        b = 255

    #turn of with button
    if red == 255:
        r = 0
        g = 0
        b = 0
    

    print("xval = ", red, "yval = ", green)
    print("r = ", r, "g = ", g, "b = ", b)

    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (r, g, b)
        strip.write()