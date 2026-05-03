from sqlalchemy.orm import Session
from app.models import Feedback
from app.schemas import FeedbackCreate
from typing import List, Optional

class FeedbackService:
    @staticmethod
    def create_feedback(db: Session, feedback: FeedbackCreate) -> Feedback:
        """Create new feedback"""
        db_feedback = Feedback(**feedback.dict())
        db.add(db_feedback)
        db.commit()
        db.refresh(db_feedback)
        return db_feedback
    
    @staticmethod
    def get_feedback(db: Session, feedback_id: int) -> Optional[Feedback]:
        """Get feedback by ID"""
        return db.query(Feedback).filter(Feedback.id == feedback_id).first()
    
    @staticmethod
    def get_all_feedback(db: Session, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get all feedback with pagination"""
        return db.query(Feedback).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_average_rating(db: Session) -> float:
        """Get average rating across all feedback"""
        result = db.query(Feedback).all()
        if not result:
            return 0.0
        total_rating = sum(f.rating for f in result)
        return total_rating / len(result)
    
    @staticmethod
    def get_feedback_by_booking(db: Session, booking_id: int) -> Optional[Feedback]:
        """Get feedback for a specific booking"""
        return db.query(Feedback).filter(Feedback.booking_id == booking_id).first()
