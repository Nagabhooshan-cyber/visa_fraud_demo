# api/db.py
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./transactions.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

from datetime import datetime

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String, unique=True, index=True)
    card_token = Column(String, index=True)
    merchant_id = Column(String)
    amount = Column(Float)
    timestamp = Column(DateTime)
    features = Column(JSON)
    score = Column(Float)
    label = Column(String)  # "fraud"/"legit"/"unknown"
    raw = Column(JSON)

def init_db():
    Base.metadata.create_all(bind=engine)
