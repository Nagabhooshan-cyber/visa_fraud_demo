# dashboard/dashboard.py
import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

DB = "transactions.db"  # will be created in api

st.title("Fraud Dashboard ")

conn = sqlite3.connect(DB, check_same_thread=False)
c = conn.cursor()

def fetch_recent(n=50):
    df = pd.read_sql_query("SELECT id, transaction_id, amount, timestamp, merchant_id, score, label FROM transactions ORDER BY id DESC LIMIT ?", conn, params=(n,))
    return df

df = fetch_recent(100)
st.subheader("Recent Transactions")
st.dataframe(df)

st.subheader("Flagged (score > 0.6 or label == 'fraud')")
flagged = pd.read_sql_query("SELECT id,transaction_id,amount,timestamp,merchant_id,score,label FROM transactions WHERE score>0.6 OR label='fraud' ORDER BY id DESC LIMIT 200", conn)
st.dataframe(flagged)

# label update
st.subheader("Manual labeling")
tid = st.text_input("Enter transaction_id to label (copy from above)")
new_label = st.selectbox("Label", ["legit","fraud"])
if st.button("Apply label"):
    if not tid:
        st.warning("Paste transaction_id")
    else:
        c.execute("UPDATE transactions SET label=? WHERE transaction_id=?", (new_label, tid))
        conn.commit()
        st.success("Updated")
