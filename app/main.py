from fastapi import FastAPI, UploadFile, File, Depends
from sqlalchemy.orm import Session
from .database import engine, get_db
from . import models
from .ocr import extract_text
from .parser import parse_receipt

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SnapLedger",
    description="Receipt scanner and expense tracker API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "SnapLedger is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/receipts/scan")
async def scan_receipt(file: UploadFile = File(...), db: Session = Depends(get_db)):
    image_bytes = await file.read()
    raw_text = extract_text(image_bytes)
    parsed = parse_receipt(raw_text)

    transaction = models.Transaction(
        merchant=parsed["merchant"],
        amount=parsed["amount"],
        date=parsed["date"],
        category=parsed["category"],
        raw_text=raw_text
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return {
        "id": transaction.id,
        "merchant": transaction.merchant,
        "amount": transaction.amount,
        "date": transaction.date,
        "category": transaction.category
    }