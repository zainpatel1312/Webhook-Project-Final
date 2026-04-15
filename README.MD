# Webhook Receiver API

## Features:
- Webhook endpoint (/webhook)
- Signature validation
- SQLite database
- Idempotency (no duplicates)

## Run locally:

pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload

## Test:

Use Postman or browser:
http://127.0.0.1:8000/docsgit