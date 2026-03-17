import random
import time
from datetime import datetime, UTC
from app.sdk.hub_client import HubClient

ROOMS = [
    ("sensor_living_room_01", "living_room"),
    ("sensor_bedroom_01", "bedroom"),
    ("sensor_kitchen_01", "kitchen"),
]

def generate_reading(device_id: str, room: str) -> dict:
    return {
        "device_id": device_id,
        "room": room,
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(35, 65), 2),
        "light": round(random.uniform(100, 700), 2),
        "motion": random.choice([True, False]),
        "air_quality": round(random.uniform(10, 85), 2),
        "timestamp": datetime.now(UTC).isoformat()
    }

if __name__ == "__main__":
    client = HubClient("http://127.0.0.1:8000")

    print("Starting continuous sensor simulation... Press Ctrl+C to stop.")

    while True:
        for device_id, room in ROOMS:
            payload = generate_reading(device_id, room)

            try:
                result = client.send_reading(payload)
                print(f"Sent from {room}: {payload}")
                print(f"API response: {result}")
            except Exception as e:
                print(f"Failed to send reading for {room}: {e}")

        print("Waiting 5 seconds before next batch...\n")
        time.sleep(5)
