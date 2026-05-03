from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.database import Base

class VehicleStatus(str, enum.Enum):
    ACTIVE = "active"
    MAINTENANCE = "maintenance"
    INACTIVE = "inactive"

class Vehicle(Base):
    __tablename__ = "vehicles"
    
    id = Column(Integer, primary_key=True, index=True)
    registration_number = Column(String(50), unique=True, index=True)
    vehicle_type = Column(String(50))  # Bus, Metro, Train
    capacity = Column(Integer)
    current_latitude = Column(Float, default=0.0)
    current_longitude = Column(Float, default=0.0)
    status = Column(Enum(VehicleStatus), default=VehicleStatus.ACTIVE)
    driver_name = Column(String(100))
    fuel_level = Column(Float, default=100.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    bookings = relationship("Booking", back_populates="vehicle")
    routes = relationship("Route", back_populates="vehicle")
