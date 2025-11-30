from machine import Pin, time_pulse_us
import time


TRIG = Pin(5, Pin.OUT)
ECHO = Pin(18, Pin.IN)

def measure_distance():
    TRIG.value(0)
    time.sleep_us(2)
    TRIG.value(1)
    time.sleep_us(10)
    TRIG.value(0)


    duration = time_pulse_us(ECHO, 1, 30000)  
    
    if duration < 0:
        return None  

    distance_cm = (duration * 0.0343) / 2
    return distance_cm

while True:
    dist = measure_distance()
    if dist is not None:
        print("Odległość: {:.1f} cm".format(dist))
    else:
        print("Brak odczytu")
    time.sleep(1)