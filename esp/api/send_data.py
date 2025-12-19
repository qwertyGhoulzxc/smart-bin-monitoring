from math import ceil
from typing import Optional

import ujson
import urequests
from config import load_env
from constants import TRASH_DEEP
from get_id_and_location import get_id_and_location

env = load_env()
SERVER_URL = env.get("SERVER_URL")
data = get_id_and_location()


def percentage_of_trash(distance: Optional[float]) -> Optional[int]:
    """
    Calculate percentage of trash in the bin

    Args (float | None): distance to trash

    Returns (int | None): int in rage [0, 100]
    """
    fill_percentage = (
        ceil((TRASH_DEEP - distance) / TRASH_DEEP) if distance is not None else None
    )
    if fill_percentage > 100 or fill_percentage < 0:
        fill_percentage = None
    return fill_percentage


def send_data(distance: Optional[float], temperature: Optional[int]) -> None:
    """
    Sending sensor condition to the server

    Args:
        distance (float | None): distance to trash
        temperature (int | None): temperature
    """

    payload = {
        "fillPercentage": percentage_of_trash(distance),
        "temperature": temperature,
        "id": data[0],
        "location": data[1],
    }

    try:
        url = f"{SERVER_URL}/sensor/update-sensor-data"
        r = urequests.post(
            url, data=ujson.dumps(payload), headers={"Content-Type": "application/json"}
        )
        print("HTTP:", r.status_code)
        r.close()
    except Exception as e:
        print("Error sending data:", e)
