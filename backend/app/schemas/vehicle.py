from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VehicleCreate(BaseModel):
    registration_number: str
    vehicle_type: str
    capacity: int
    driver_name: str

class VehicleUpdate(BaseModel):
    registration_number: Optional[str] = None
    vehicle_type: Optional[str] = None
    capacity: Optional[int] = None
    driver_name: Optional[str] = None
    status: Optional[str] = None
    current_latitude: Optional[float] = None
    current_longitude: Optional[float] = None
    fuel_level: Optional[float] = None

class VehicleResponse(BaseModel):
    id: int
    registration_number: str
    vehicle_type: str
    capacity: int
    driver_name: str
    status: str
    current_latitude: float
    current_longitude: float
    fuel_level: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
