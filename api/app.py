# api/app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from api.features import featurize, vectorize
from api.db import init_db, SessionLocal, Transaction
import joblib, os
from datetime import datetime
import numpy as np

app = FastAPI(title="Visa-Fraud-Demo")
init_db()
model_path = os.path.join(os.path.dirname(__file__),"model.joblib")
model = joblib.load(model_path)

# very simple in-memory history for demo
HISTORY = {}

class Txn(BaseModel):
    transaction_id: str
    card_token: str
    merchant_id: str
    amount: float
    currency: str
    timestamp: str
    merchant_country: str
    card_country: str
    device_id: str
    ip_address: str

@app.post("/ingest")
def ingest(txn: Txn):
    # compute history summary per card_token
    h = HISTORY.get(txn.card_token, {"count_1h":0, "avg_amount_24h":0.0, "seen_merchants":set()})
    feats = featurize(txn.dict(), history_summary=h)
    X = np.array([vectorize(feats)])
    score = float(model.predict_proba(X)[0][1])
    label = "fraud" if score>0.6 else "legit"  # threshold
    # business rule override
    if txn.amount > 10000 and txn.merchant_country != txn.card_country:
        label = "fraud"
    # store to DB
    db = SessionLocal()
    t = Transaction(
        transaction_id=txn.transaction_id,
        card_token=txn.card_token,
        merchant_id=txn.merchant_id,
        amount=txn.amount,
        timestamp=datetime.fromisoformat(txn.timestamp),
        features=feats,
        score=score,
        label=label,
        raw=txn.dict()
    )
    db.add(t); db.commit(); db.close()
    # update in-memory history
    h["count_1h"] = h.get("count_1h",0) + 1
    h["avg_amount_24h"] = (h.get("avg_amount_24h",0)* (h.get("count_1h",1)-1) + txn.amount) / h.get("count_1h",1)
    h["seen_merchants"].add(txn.merchant_id)
    HISTORY[txn.card_token] = h
    return {"transaction_id": txn.transaction_id, "score": score, "label": label}
