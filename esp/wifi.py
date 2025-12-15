import network
from time import sleep
from config import load_env
def connect_to_wifi():
    env = load_env()
    SSID = env.get("WIFI_SSID")
    PASSWORD = env.get("WIFI_PASSWORD")
    sta = network.WLAN(network.STA_IF)
    sta.active(True)
    print("Connecting to WiFi...")
    sta.connect(SSID, PASSWORD)

    for i in range(20):
        if sta.isconnected():
            break
        sleep(0.5)

    if sta.isconnected():
        print("✅ Connected!")
        print("ESP IP:", sta.ifconfig())
    else:
        print("❌ Failed to connect")