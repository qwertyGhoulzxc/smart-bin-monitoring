import dht
from machine import Pin


d = dht.DHT11(Pin(14))
def measure_temperature():
	try:
		d.measure()
		return d.temperature()
	except OSError as e:
		return None
