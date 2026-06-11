## SnapLedger
A receipt scanning and expense tracking REST API. Upload a receipt image and SnapLedger extracts the merchant, amount, date and category automatically using OCR — saving it to a PostgreSQL database.

## Features
- Receipt scanning via image upload
- OCR text extraction with image preprocessing(greyscale+ contrast enhancement)
- Automatic parsing of merchant name, total amount and date
- Structured storage in PostgreSQL
- Rule-based expense categorisation(Food, drink, transport etc.)
- Auto-generated API docs via Swagger UI