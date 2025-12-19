import ubinascii
from network import WLAN


# FOR INIT
def get_id_and_location():
    """
    Returns unique sensor ID and its location.

    Returns:
            tuple[str, dict]: Tuple with sensor ID and location dictionary.
                    Location dict contains:
                            - lat (float): Latitude
                            - lon (float): Longitude
    """
    # now location is hardcoded for every sensor
    wlan = WLAN()
    mac = ubinascii.hexlify(wlan.config("mac")).decode()
    return (
        f"ESP32_{mac}",
        {
            "lat": 53.123456,
            "lon": 18.987654,
        },
    )
