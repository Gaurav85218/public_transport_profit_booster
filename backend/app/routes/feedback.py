from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import FeedbackCreate, FeedbackResponse
from app.services import FeedbackService
from typing import List

router = APIRouter(prefix="/feedback", tags=["feedback"])

@router.post("/", response_model=FeedbackResponse)
def create_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    """Create new feedback"""
    return FeedbackService.create_feedback(db, feedback)

@router.get("/", response_model=List[FeedbackResponse])
def get_feedback(skip: int = Query(0), limit: int = Query(100), db: Session = Depends(get_db)):
    """Get all feedback"""
    return FeedbackService.get_all_feedback(db, skip, limit)

@router.get("/{feedback_id}", response_model=FeedbackResponse)
def get_feedback_by_id(feedback_id: int, db: Session = Depends(get_db)):
    """Get feedback by ID"""
    feedback = FeedbackService.get_feedback(db, feedback_id)
    if not feedback:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return feedback

@router.get("/booking/{booking_id}", response_model=FeedbackResponse)
def get_feedback_by_booking(booking_id: int, db: Session = Depends(get_db)):
    """Get feedback for a specific booking"""
    feedback = FeedbackService.get_feedback_by_booking(db, booking_id)
    if not feedback:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return feedback

@router.get("/rating/average")
def get_average_rating(db: Session = Depends(get_db)):
    """Get average rating"""
    avg_rating = FeedbackService.get_average_rating(db)
    return {"average_rating": avg_rating}
