from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.database import Base

class BookingStatus(str, enum.Enum):
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    booking_reference = Column(String(50), unique=True, index=True)
    route_id = Column(Integer, ForeignKey("routes.id"))
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))
    passenger_name = Column(String(100))
    passenger_email = Column(String(100))
    passenger_phone = Column(String(20))
    seat_number = Column(String(10))
    fare = Column(Float)
    status = Column(Enum(BookingStatus), default=BookingStatus.CONFIRMED)
    booking_date = Column(DateTime, default=datetime.utcnow)
    travel_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    route = relationship("Route", back_populates="bookings")
    vehicle = relationship("Vehicle", back_populates="bookings")
