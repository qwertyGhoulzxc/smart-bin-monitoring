# TODO: app logic with sql queries
from time import sleep, ticks_diff, ticks_ms

from api.send_data import send_data
from constants import (
    DHT_INTERVAL,
    FIRE_TEMPERATURE,
    ULTRASONIC_INTERVAL,
    ULTRASONIC_INTERVALS_BETWEEN_MEANDERINGS,
)
from sensors.buzzerSensor import buzzer_off, buzzer_on
from sensors.hcsr04Sensor import measure_distance
from sensors.temperatureSensor import measure_temperature
from wifi import connect_to_wifi

connect_to_wifi()

last_ultrasonic = ticks_ms()
last_dht = ticks_ms()
distance = None
temperature = None

distance_vals = []
distance_interval = 0
while True:
    now = ticks_ms()
    # measure temperature
    if ticks_diff(now, last_dht) >= DHT_INTERVAL:
        temperature = measure_temperature()
        if temperature is not None and temperature >= FIRE_TEMPERATURE:
            buzzer_on()
            send_data(distance, temperature)

        else:
            buzzer_off()
        last_dht = now

    # measure distance
    if ticks_diff(now, last_ultrasonic) >= distance_interval:
        distance = measure_distance()
        distance_vals.append(distance)
        if len(distance_vals) >= 3:
            send_data(sum(distance_vals) / 3, temperature)
            distance_vals = []
            distance_interval = ULTRASONIC_INTERVAL
        else:
            distance_interval = ULTRASONIC_INTERVALS_BETWEEN_MEANDERINGS
        last_ultrasonic = now

    sleep(0.1)
