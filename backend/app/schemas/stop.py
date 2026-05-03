from pydantic import BaseModel
from datetime import datetime

class StopCreate(BaseModel):
    route_id: int
    stop_name: str
    latitude: float
    longitude: float
    stop_order: int
    arrival_time: str

class StopResponse(BaseModel):
    id: int
    route_id: int
    stop_name: str
    latitude: float
    longitude: float
    stop_order: int
    arrival_time: str
    created_at: datetime
    
    class Config:
        from_attributes = True
