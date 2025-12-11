import os
import json
import time
import random
from datetime import datetime, timezone

from dotenv import load_dotenv
from azure.iot.device import IoTHubDeviceClient, Message

load_dotenv()

SEND_INTERVAL = int(os.getenv("SEND_INTERVAL_SECONDS", "10"))

DEVICE_CONFIGS = [
    {
        "name": "Dow's Lake",
        "location": "DowsLake",
        "env_var": "IOTHUB_DEVICE_CONNECTION_STRING_DOWS"
    },
    {
        "name": "Fifth Avenue",
        "location": "FifthAvenue",
        "env_var": "IOTHUB_DEVICE_CONNECTION_STRING_FIFTH"
    },
    {
        "name": "NAC",
        "location": "NAC",
        "env_var": "IOTHUB_DEVICE_CONNECTION_STRING_NAC"
    }
]


def create_clients():
    clients = []
    for cfg in DEVICE_CONFIGS:
        conn_str = os.getenv(cfg["env_var"])
        if not conn_str:
            print(f"Missing connection string for {cfg['name']} ({cfg['env_var']})")
            continue
        client = IoTHubDeviceClient.create_from_connection_string(conn_str)
        clients.append((cfg, client))
    return clients


def generate_sensor_payload(location: str) -> dict:
    # nice but simple ranges
    ice_thickness = random.uniform(15, 40)           # cm
    surface_temp = random.uniform(-8, 2)             # °C
    snow_accum = random.uniform(0, 10)               # cm
    external_temp = random.uniform(-15, 5)           # °C

    return {
        "location": location,
        "iceThicknessCm": round(ice_thickness, 2),
        "surfaceTempC": round(surface_temp, 2),
        "snowAccumulationCm": round(snow_accum, 2),
        "externalTempC": round(external_temp, 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def main():
    clients = create_clients()
    if not clients:
        print("No clients created. Check your .env file.")
        return

    print("Starting sensor simulation. Press Ctrl+C to stop.")
    try:
        while True:
            for cfg, client in clients:
                payload = generate_sensor_payload(cfg["location"])
                msg = Message(json.dumps(payload))
                msg.content_type = "application/json"
                msg.content_encoding = "utf-8"

                client.send_message(msg)
                print(f"[{datetime.now()}] Sent from {cfg['name']}: {payload}")

            time.sleep(SEND_INTERVAL)
    except KeyboardInterrupt:
        print("Stopping simulation...")
    finally:
        for _, client in clients:
            client.shutdown()


if __name__ == "__main__":
    main()
