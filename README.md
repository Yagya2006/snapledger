## SnapLedger
A receipt scanning and expense tracking REST API. Upload a receipt image and SnapLedger extracts the merchant, amount, date and category automatically using OCR — saving it to a PostgreSQL database.

## Features
- Receipt scanning via image upload
- OCR text extraction with image preprocessing(greyscale+ contrast enhancement)
- Automatic parsing of merchant name, total amount and date
- Structured storage in PostgreSQL
- Rule-based expense categorisation(Food, drink, transport etc.)
- Auto-generated API docs via Swagger UI

## Setup
**1. Clone the repo**
```bash
git clone git clone https://github.com/Yagya2006/snapledger.git
cd snapledger
```

**2. Install dependencies**
```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv pytesseract pillow python-multipart
```

**3. Install Tesseract OCR**

Download and install from: https://github.com/UB-Mannheim/tesseract/wiki

**4. Create a `.env` file**

DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/snapledger

**5. Create the database**

Create a database called `snapledger` in PostgreSQL.

**6. Run the API**
```bash
uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` to test via Swagger UI.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Health check |
| GET | /health | Server status |
| POST | /receipts/scan | Upload receipt image and extract data |
