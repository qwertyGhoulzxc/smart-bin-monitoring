from hcsr04 import HCSR04

sensor = HCSR04(trigger_pin=5, echo_pin=18, echo_timeout_us=10000)


def measure_distance() -> float:
    """
    Measure distance to the sensor

    Returns (float): distance in cm
    """
    distance = sensor.distance_cm()
    return distance
