from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BookingCreate(BaseModel):
    route_id: int
    vehicle_id: int
    passenger_name: str
    passenger_email: str
    passenger_phone: str
    seat_number: str
    travel_date: datetime

class BookingCancel(BaseModel):
    reason: Optional[str] = None

class BookingResponse(BaseModel):
    id: int
    booking_reference: str
    route_id: int
    vehicle_id: int
    passenger_name: str
    passenger_email: str
    passenger_phone: str
    seat_number: str
    fare: float
    status: str
    booking_date: datetime
    travel_date: datetime
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
