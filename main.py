#BLINK is a pico test, uncomment to test if pico works, comment again after end test, to not make infinite loop
#import BLINK
from machin import Pin, ADC
import time, neopixel

#neopixel
num_of_leds = 60
np = neopixel.NeoPixel(Pin(3), num_of_leds)

#joystick
x = ADC(26)
y = ADC(27)

def readJoyStick():
    return x.read_u16(), y.read_u16()

while True:
    x_val, y_val = readJoyStick()
    
    brightness = x_val
