from machine import Pin, ADC
import neopixel, time

num_leds = 60
pin = 19
np = neopixel.NeoPixel(Pin(pin), num_leds)

#joystick
x = ADC(26)
y = ADC(27)

while True:
    for i in range(num_leds):
        np[i] = (64, 0, 0 )    
    np.write()
    time.sleep(1)
    
    for i in range(num_leds):
        np[i] = (0, 64, 0 )

    np.write()
    time.sleep(1)

    for i in range(num_leds):
        np[i] = (0, 0 , 64)
    np.write()
    time.sleep(1)
    
    print(x.read_u16(), y.read_u16())
    time.sleep(1)

    for i in range(num_leds):
        np[i] = (0, 0, 0)
    np.write()
    time.sleep(1)
    