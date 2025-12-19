import dht
from machine import Pin

d = dht.DHT11(Pin(14))


def measure_temperature() -> int:
    """
    Measure temperature by temperature sensor

    Returns (int): temperature in celsius degrees
    """
    try:
        d.measure()
        return d.temperature()
    except OSError:
        return None
