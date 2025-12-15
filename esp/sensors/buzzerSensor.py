from machine import Pin

buzzer = Pin(25, Pin.OUT)

def buzzer_on():
	buzzer.value(1)

def buzzer_off():
	buzzer.value(0)