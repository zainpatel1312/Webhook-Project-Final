from fastapi import FastAPI, Request, Header, HTTPException
from database import engine, SessionLocal
from models import Base, WebhookData

# table create
Base.metadata.create_all(bind=engine)

app = FastAPI()

SECRET = "mysecret123"

@app.post("/webhook")
async def webhook(request: Request, x_signature: str = Header(None)):
    
    # 🔐 Step 1: Signature check
    if x_signature != SECRET:
        raise HTTPException(status_code=401, detail="Invalid signature")

    # 📥 data lo
    body = await request.json()
    event_id = body.get("id")

    db = SessionLocal()

    # 🔁 duplicate check
    existing = db.query(WebhookData).filter(WebhookData.event_id == event_id).first()
    if existing:
        return {"message": "Duplicate event ignored"}

    # 💾 save data
    new_data = WebhookData(
        event_id=event_id,
        data=str(body)
    )

    db.add(new_data)
    db.commit()
    db.close()

    return {"message": "Webhook received"}