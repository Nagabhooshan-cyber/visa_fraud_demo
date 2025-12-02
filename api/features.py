# api/features.py
from datetime import datetime
import math

# simple featurizer: expand later
def featurize(txn, history_summary=None):
    # txn: dict
    # history_summary: dict with precomputed counters (optional)
    ts = datetime.fromisoformat(txn["timestamp"])
    hour = ts.hour
    amount = float(txn["amount"])
    merchant = txn["merchant_id"]
    # simple features
    rolling_count_1h = history_summary.get("count_1h", 0) if history_summary else 0
    avg_amount_24h = history_summary.get("avg_amount_24h", amount) if history_summary else amount
    new_merchant_flag = 1 if history_summary and merchant not in history_summary.get("seen_merchants", set()) else 0
    geo_diff = 0  # placeholder for distance
    return {
      "amount": amount,
      "hour": hour,
      "rolling_count_1h": rolling_count_1h,
      "avg_amount_24h": avg_amount_24h,
      "new_merchant_flag": new_merchant_flag,
      "geo_diff": geo_diff
    }

def vectorize(feat_dict):
    # fixed ordering
    return [
      feat_dict["amount"],
      feat_dict["hour"],
      feat_dict["rolling_count_1h"],
      feat_dict["avg_amount_24h"],
      feat_dict["new_merchant_flag"],
      feat_dict["geo_diff"]
    ]
