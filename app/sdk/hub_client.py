
import requests

class HubClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def send_reading(self, payload: dict) -> dict:
        response = requests.post(f"{self.base_url}/readings", json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
