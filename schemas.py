from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class EventOut(BaseModel):
    id: int
    event_type: str
    track_id: Optional[int]
    zone: str
    confidence: float
    message: str
    timestamp: datetime

    class Config:
        from_attributes = True


class DetectionOut(BaseModel):
    id: int
    frame_number: int
    track_id: int
    x1: int
    y1: int
    x2: int
    y2: int
    confidence: float
    timestamp: datetime

    class Config:
        from_attributes = True
