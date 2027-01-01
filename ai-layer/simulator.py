"""Acts as a temperature sensor: python simulator.py BATCH_CODE"""
import json
import os
import random
import sys
import time
import urllib.request
from datetime import datetime, timezone

API = os.getenv("API_URL", "http://localhost:4000")
KEY = os.getenv("SENSOR_API_KEY", "")

for i in range(30):
    temp = 19.0 if i == 20 else round(random.uniform(10.5, 12.5), 1)
    body = {"batchCode": sys.argv[1], "temperatureC": temp,
            "recordedAt": datetime.now(timezone.utc).isoformat()}
    headers = {"Content-Type": "application/json", "X-Device-Key": KEY}
    request = urllib.request.Request(API + "/api/sensors/readings",
                                     json.dumps(body).encode(), headers)
    print(temp, urllib.request.urlopen(request, timeout=90).status)
    time.sleep(2)
