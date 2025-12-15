from network import WLAN
import ubinascii

#FOR INIT
def get_id_and_location():
	wlan = WLAN()
	mac = ubinascii.hexlify(wlan.config('mac')).decode()
	return  (f"ESP32_{mac}", {
		"lat": 53.123456,
		"lon": 18.987654,
	})