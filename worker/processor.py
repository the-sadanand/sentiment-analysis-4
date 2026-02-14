import requests
import os
import random

API = os.getenv("API_URL","http://localhost:8000")

SAMPLES = [
    "I love this product",
    "This is terrible service",
    "Average experience",
    "Amazing support",
    "Bad quality"
]

def process():
    text = random.choice(SAMPLES)
    try:
        requests.post(f"{API}/ingest", json={"text": text})
        print("sent:", text)
    except Exception as e:
        print("worker error", e)
