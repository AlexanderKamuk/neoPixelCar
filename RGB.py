from machine import Pin, ADC
import neopixel, time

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

def rgbBlink():
    global r, g, b
    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (64, 0, 0)
        strip.write()
    time.sleep(1)

    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (0, 64, 0)
        strip.write()
    time.sleep(1)
    
    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (0, 0, 64)
        strip.write()
    time.sleep(1)

def R():
    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (64, 0, 0)
        strip.write()

def G():
    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (0, 64, 0)
        strip.write()

def B():
    for strip in npStrips:
        for i in range(num_of_leds):
            strip[i] = (0, 0, 64)
        strip.write()
