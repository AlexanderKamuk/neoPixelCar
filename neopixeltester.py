from machine import Pin, ADC
import neopixel, time

num_leds = 60
pin = 3
np = neopixel.NeoPixel(Pin(pin), num_leds)

#joystick
x = ADC(26)
y = ADC(27)

while True:
    for i in range(num_leds):
        np[i] = (125, 0, 0 )
    for i in range(10, num_leds):
        np[i] = (0, 125, 0)
    
    np.write()
    time.sleep(1)
    
    for i in range(num_leds):
        np[i] = (0, 125, 0 )
    for i in range(10, num_leds):
        np[i] = (125, 0, 0)

    np.write()
    time.sleep(1)
    
    print(x.read_u16(), y.read_u16())
    time.sleep(1)
    