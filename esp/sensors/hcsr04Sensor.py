from hcsr04 import HCSR04
from time import sleep
from math import ceil

sensor = HCSR04(trigger_pin=5, echo_pin=18, echo_timeout_us=10000)

def measure_distance():
	distance = sensor.distance_cm()
	return distance

# def measure_distance():
#     res = 0
#     count = 0
#     interval = 0.2
#     measurements = 3

#     for i in range(measurements):
#         distance = sensor.distance_cm()
#         if distance is not None:
#             res = distance if res < distance else res
#             count += 1
#         if i < measurements - 1:
#             sleep(interval) 

#     if count == 0:
#         return None
#     return ceil(res)
