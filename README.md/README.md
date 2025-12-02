
# 💳 Real-Time Transaction Fraud Detection Demo

An end-to-end **real-time fraud detection system** inspired by Visa/Mastercard transaction pipelines.  
Includes: API, ML model, simulator, dashboard, and SQLite storage — perfect for showcasing fintech engineering skills.

---

## 📌 Features
- FastAPI backend for real-time fraud scoring  
- ML model (Logistic Regression) stored as `model.joblib`  
- SQLite database for transaction logging  
- Streamlit dashboard for monitoring  
- Transaction simulator for testing high-volume activity  
- Manual labeling support for fraud analysts  

---

## 🗂 Project Structure
```

visa_fraud_demo/
│
├── api/
│   ├── app.py
│   ├── features.py
│   ├── model.joblib
│
├── trainer/
│   ├── train_model.py
│
├── simulator/
│   ├── simulator.py
│
├── dashboard/
│   ├── dashboard.py
│
├── utils/
│   ├── post_test_txn.py
│   ├── check_db.py
│
├── transactions.db
├── requirements.txt
└── README.md

````

---

## ⚙️ Setup & Installation

### Create virtual environment
```bash
python -m venv venv
````

### Activate (PowerShell)

```bash
venv\Scripts\Activate.ps1
```

### Install requirements

```bash
pip install -r requirements.txt
```

---

## 🚀 Start the API (FastAPI)

```bash
uvicorn api.app:app --reload --port 8000
```

Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧪 Send Test Transaction

```bash
python utils/post_test_txn.py
```

Check DB:

```bash
python utils/check_db.py
```

---

## 🔁 Start Transaction Simulator

```bash
python simulator/simulator.py
```

This continuously hits the `/ingest` endpoint and writes scored results to SQLite.

---

## 📊 Start Dashboard (Streamlit)

```bash
streamlit run dashboard/dashboard.py
```

Dashboard: [http://localhost:8501](http://localhost:8501)

Shows:

* Recent transactions
* Fraud scores
* Flagged items
* Manual override tools

---

## 🧠 ML Model

* Algorithm: Logistic Regression
* Stored in `api/model.joblib`
* Re-train with:

```bash
python trainer/train_model.py
```

---

## 🗄 Database

SQLite file: `transactions.db`

Columns:

* id
* transaction_id
* amount
* timestamp
* merchant_id
* score
* label

---



