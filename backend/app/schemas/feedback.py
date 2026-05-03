from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class FeedbackCreate(BaseModel):
    booking_id: Optional[int] = None
    passenger_name: str
    passenger_email: str
    rating: float
    vehicle_cleanliness_rating: Optional[float] = None
    comment: str

class FeedbackResponse(BaseModel):
    id: int
    booking_id: Optional[int]
    passenger_name: str
    passenger_email: str
    rating: float
    vehicle_cleanliness_rating: Optional[float]
    comment: str
    created_at: datetime
    
    class Config:
        from_attributes = True
