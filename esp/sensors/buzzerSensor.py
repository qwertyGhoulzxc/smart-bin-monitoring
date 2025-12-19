from machine import Pin

buzzer = Pin(25, Pin.OUT)


def buzzer_on() -> None:
    buzzer.value(1)


def buzzer_off() -> None:
    buzzer.value(0)
