from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Time
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Route(Base):
    __tablename__ = "routes"
    
    id = Column(Integer, primary_key=True, index=True)
    route_number = Column(String(50), unique=True, index=True)
    source = Column(String(100))
    destination = Column(String(100))
    distance = Column(Float)  # in km
    estimated_duration = Column(Integer)  # in minutes
    base_fare = Column(Float)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    departure_time = Column(Time)
    arrival_time = Column(Time)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    vehicle = relationship("Vehicle", back_populates="routes")
    stops = relationship("Stop", back_populates="route", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="route")
