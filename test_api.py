
import requests
from datetime import datetime

URL = "https://kom-way.cyclingdatahub.com/api/v1/full-weather"

payload = {
    "latitude": 0,
    "longitude": 0,
    "device_id": "-1"
}

try:
    response = requests.post(URL, json=payload, timeout=20)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if response.status_code == 200:
        print(f"[{timestamp}] OK - Kom-Way API is running")
    else:
        print(f"[{timestamp}] FAILED - HTTP {response.status_code}")
        print(response.text[:300])

except requests.RequestException as e:
    print(f"[{datetime.now()}] ERROR - {e}")
