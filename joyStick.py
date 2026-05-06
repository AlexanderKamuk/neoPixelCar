from machine import Pin, ADC
import time

x = ADC(26)
y = ADC(27)


def thumbStick_x():
    xread = x.read_u16()    
    print("x = ", xread)

def thumbStick_y():
    yread = y.read_u16()
    print("y = ", yread)
