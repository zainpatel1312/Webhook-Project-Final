from sqlalchemy import Column, Integer, String
from database import Base

class WebhookData(Base):
    __tablename__ = "webhooks"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(String, unique=True)
    data = Column(String)