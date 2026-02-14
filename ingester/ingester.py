import requests
import os
import time

API = os.getenv("API_URL","http://localhost:8000")

texts = [
    "Great platform",
    "Very bad app",
    "Nice UI",
    "Worst experience",
    "Okay service"
]

for t in texts:
    try:
        requests.post(f"{API}/ingest", json={"text": t})
        print("ingested:", t)
    except Exception as e:
        print(e)
    time.sleep(2)
