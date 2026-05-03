from pydantic import BaseModel
from datetime import datetime, time
from typing import Optional, List

class StopSchema(BaseModel):
    stop_name: str
    latitude: float
    longitude: float
    stop_order: int
    arrival_time: str

class RouteCreate(BaseModel):
    route_number: str
    source: str
    destination: str
    distance: float
    estimated_duration: int
    base_fare: float
    vehicle_id: int
    departure_time: time
    arrival_time: time
    stops: Optional[List[StopSchema]] = []

class RouteUpdate(BaseModel):
    route_number: Optional[str] = None
    source: Optional[str] = None
    destination: Optional[str] = None
    distance: Optional[float] = None
    estimated_duration: Optional[int] = None
    base_fare: Optional[float] = None
    vehicle_id: Optional[int] = None
    departure_time: Optional[time] = None
    arrival_time: Optional[time] = None

class RouteResponse(BaseModel):
    id: int
    route_number: str
    source: str
    destination: str
    distance: float
    estimated_duration: int
    base_fare: float
    vehicle_id: int
    departure_time: time
    arrival_time: time
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
