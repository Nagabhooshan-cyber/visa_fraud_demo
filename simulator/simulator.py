# simulator/simulator.py
import time, random, uuid, requests
from datetime import datetime
API_URL = "http://localhost:8000/ingest"  # API endpoint

MERCHANTS = ["M1","M2","M3","M4","M5"]
COUNTRIES = ["IN","US","GB","SG","AE"]

def gen_transaction():
    amount = round(random.expovariate(1/50) * 50, 2)
    return {
      "transaction_id": str(uuid.uuid4()),
      "card_token": "tok_" + str(random.randint(1,200)),  # token instead of PAN
      "merchant_id": random.choice(MERCHANTS),
      "amount": amount,
      "currency": "INR",
      "timestamp": datetime.utcnow().isoformat(),
      "merchant_country": random.choice(COUNTRIES),
      "card_country": "IN",
      "device_id": "dev_" + str(random.randint(1,300)),
      "ip_address": f"10.0.{random.randint(0,255)}.{random.randint(0,255)}"
    }

def post(tx):
    try:
        r = requests.post(API_URL, json=tx, timeout=5)
        print("sent", tx["transaction_id"], "->", r.status_code, r.json())
    except Exception as e:
        print("error", e)

if __name__ == "__main__":
    while True:
        t = gen_transaction()
        post(t)
        # random bursts of fraud-like behavior
        time.sleep(random.uniform(0.05, 0.4))
