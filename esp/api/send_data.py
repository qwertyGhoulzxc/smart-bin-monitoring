import urequests
import ujson
from config import load_env
from get_id_and_location import get_id_and_location

env = load_env()
SERVER_URL = env.get("SERVER_URL")
data = get_id_and_location()

def send_data(distance, temperature):
    print(data)
    payload = {
        "distance": distance,
        "temperature": temperature,
        "id": data[0],
        "location": data[1]
    }

    try:
        url = f"{SERVER_URL}/sensor/update-sensor-data"
        print("POST ->", url)

        r = urequests.post(
            url,
            data=ujson.dumps(payload),
            headers={"Content-Type": "application/json"}
        )
        print("HTTP:", r.status_code)
        r.close()
    except Exception as e:
        print("Error sending data:", e)