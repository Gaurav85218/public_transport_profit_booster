from sqlalchemy.orm import Session
from app.models import Booking, Route
from app.schemas import BookingCreate
from typing import List, Optional
import random
import string
from datetime import datetime

class BookingService:
    @staticmethod
    def generate_booking_reference() -> str:
        """Generate unique booking reference"""
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
    
    @staticmethod
    def create_booking(db: Session, booking: BookingCreate) -> Booking:
        """Create a new booking"""
        route = db.query(Route).filter(Route.id == booking.route_id).first()
        
        db_booking = Booking(
            booking_reference=BookingService.generate_booking_reference(),
            route_id=booking.route_id,
            vehicle_id=booking.vehicle_id,
            passenger_name=booking.passenger_name,
            passenger_email=booking.passenger_email,
            passenger_phone=booking.passenger_phone,
            seat_number=booking.seat_number,
            fare=route.base_fare if route else 0,
            travel_date=booking.travel_date
        )
        db.add(db_booking)
        db.commit()
        db.refresh(db_booking)
        return db_booking
    
    @staticmethod
    def get_booking(db: Session, booking_id: int) -> Optional[Booking]:
        """Get booking by ID"""
        return db.query(Booking).filter(Booking.id == booking_id).first()
    
    @staticmethod
    def get_all_bookings(db: Session, skip: int = 0, limit: int = 100) -> List[Booking]:
        """Get all bookings with pagination"""
        return db.query(Booking).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_passenger_bookings(db: Session, passenger_email: str) -> List[Booking]:
        """Get bookings for a specific passenger"""
        return db.query(Booking).filter(Booking.passenger_email == passenger_email).all()
    
    @staticmethod
    def cancel_booking(db: Session, booking_id: int) -> Optional[Booking]:
        """Cancel a booking"""
        db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
        if db_booking:
            db_booking.status = "cancelled"
            db.commit()
            db.refresh(db_booking)
        return db_booking
    
    @staticmethod
    def get_available_seats(db: Session, route_id: int, travel_date: datetime) -> List[str]:
        """Get available seats for a route on a specific date"""
        booked_seats = db.query(Booking.seat_number).filter(
            Booking.route_id == route_id,
            Booking.travel_date == travel_date,
            Booking.status != "cancelled"
        ).all()
        
        booked_seat_numbers = [seat[0] for seat in booked_seats]
        all_seats = [f"{row}{col}" for row in range(1, 6) for col in ['A', 'B', 'C', 'D']]
        
        return [seat for seat in all_seats if seat not in booked_seat_numbers]
