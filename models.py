from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from backend.database import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, index=True)
    track_id = Column(Integer, index=True, nullable=True)
    zone = Column(String, default="store_floor")
    confidence = Column(Float, default=0.0)
    message = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)


class Detection(Base):
    __tablename__ = "detections"

    id = Column(Integer, primary_key=True, index=True)
    frame_number = Column(Integer, index=True)
    track_id = Column(Integer, index=True)
    x1 = Column(Integer)
    y1 = Column(Integer)
    x2 = Column(Integer)
    y2 = Column(Integer)
    confidence = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)
