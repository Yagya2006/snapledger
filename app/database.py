from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
import time

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def create_engine_with_retry():
    retries = 5
    for i in range(retries):
        try:
            engine = create_engine(DATABASE_URL)
            engine.connect()
            print("Database connected successfully")
            return engine
        except Exception as e:
            print(f"Database not ready, retrying in 3 seconds... ({i+1}/{retries})")
            time.sleep(3)
    raise Exception("Could not connect to database after multiple retries")

engine = create_engine_with_retry()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()