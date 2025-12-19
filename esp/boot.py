import gc
from time import sleep

from wifi import connect_to_wifi

print("starting in 3s")
sleep(3)
connect_to_wifi()

gc.collect()
