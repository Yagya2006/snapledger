from fastapi import FastAPI, UploadFile, File, Depends,HTTPException, status
from sqlalchemy.orm import Session
from .database import engine, get_db
from . import models
from .ocr import extract_text
from .parser import parse_receipt
from sqlalchemy import func
from .schemas import CategorySummary, UserCreate
from typing import List
from fastapi.security import OAuth2PasswordBearer
from .auth import hash_password, verify_password, create_token, decode_token, get_current_user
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
    
@app.get("/expenses/summary", response_model=List[CategorySummary])
def get_expense_summary(db: Session = Depends(get_db)):
    results = db.query(
        models.Transaction.category,
        func.sum(models.Transaction.amount).label("total"),
        func.count(models.Transaction.id).label("count")
    ).group_by(models.Transaction.category)\
        .order_by(func.sum(models.Transaction.amount).desc())\
        .all()
    
    return[{"category":r[0],"total":round(r[1] or 0, 2),"count":r[2] }
           for r in results
           ]
    
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")   
@app.post("/auth/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = models.User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered successfully","id": new_user.id}

@app.post("/auth/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token({"user_id": db_user.id})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/receipts/scan")
async def scan_receipt(
    file:UploadFile=File(...),
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    image_bytes = await file.read()
    raw_text = extract_text(image_bytes)
    parsed = parse_receipt(raw_text)

    transaction = models.Transaction(
        user_id=user_id,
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
    
@app.get("/expenses/summary", response_model=List[CategorySummary])
def get_summary(
    db:Session=Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    results = db.query(
        models.Transaction.category,
        func.sum(models.Transaction.amount).label("total"),
        func.count(models.Transaction.id).label("count")
    ).filter(models.Transaction.user_id == user_id)\
        .group_by(models.Transaction.category)\
        .order_by(func.sum(models.Transaction.amount).desc())\
        .all()
        
    return [{"category": r[0], "total": round(r[1] or 0, 2), "count": r[2]} for r in results]    