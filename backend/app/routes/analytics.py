from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/summary")
def get_dashboard_summary(db: Session = Depends(get_db)):
    """Get overall dashboard summary"""
    return AnalyticsService.get_dashboard_summary(db)

@router.get("/revenue")
def get_revenue_summary(days: int = Query(30), db: Session = Depends(get_db)):
    """Get revenue summary for last N days"""
    return AnalyticsService.get_revenue_summary(db, days)

@router.get("/popular-routes")
def get_popular_routes(limit: int = Query(10), db: Session = Depends(get_db)):
    """Get most popular routes"""
    return AnalyticsService.get_popular_routes(db, limit)

@router.get("/passenger-trends")
def get_passenger_trends(days: int = Query(30), db: Session = Depends(get_db)):
    """Get passenger count trends"""
    return AnalyticsService.get_passenger_trends(db, days)
