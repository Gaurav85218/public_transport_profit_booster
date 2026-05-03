from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import BookingCreate, BookingResponse, BookingCancel
from app.services import BookingService
from typing import List
from datetime import datetime

router = APIRouter(prefix="/bookings", tags=["bookings"])

@router.post("/", response_model=BookingResponse)
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    """Create a new booking"""
    return BookingService.create_booking(db, booking)

@router.get("/", response_model=List[BookingResponse])
def get_bookings(skip: int = Query(0), limit: int = Query(100), db: Session = Depends(get_db)):
    """Get all bookings"""
    return BookingService.get_all_bookings(db, skip, limit)

@router.get("/passenger/{email}", response_model=List[BookingResponse])
def get_passenger_bookings(email: str, db: Session = Depends(get_db)):
    """Get bookings for a specific passenger"""
    return BookingService.get_passenger_bookings(db, email)

@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(booking_id: int, db: Session = Depends(get_db)):
    """Get booking by ID"""
    booking = BookingService.get_booking(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.post("/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(booking_id: int, cancel_data: BookingCancel = None, db: Session = Depends(get_db)):
    """Cancel a booking"""
    booking = BookingService.cancel_booking(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.delete("/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    """Delete a booking"""
    booking = BookingService.cancel_booking(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return {"message": "Booking cancelled successfully"}

@router.get("/route/{route_id}/available-seats")
def get_available_seats(route_id: int, travel_date: str, db: Session = Depends(get_db)):
    """Get available seats for a route on a specific date"""
    try:
        travel_datetime = datetime.fromisoformat(travel_date)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format")
    
    seats = BookingService.get_available_seats(db, route_id, travel_datetime)
    return {"available_seats": seats}
