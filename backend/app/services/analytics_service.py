from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Booking, Route, Feedback, Vehicle
from datetime import datetime, timedelta
from typing import Dict, List

class AnalyticsService:
    @staticmethod
    def get_revenue_summary(db: Session, days: int = 30) -> Dict:
        """Get revenue summary for last N days"""
        start_date = datetime.utcnow() - timedelta(days=days)
        
        total_revenue = db.query(func.sum(Booking.fare)).filter(
            Booking.created_at >= start_date,
            Booking.status != "cancelled"
        ).scalar() or 0
        
        total_bookings = db.query(func.count(Booking.id)).filter(
            Booking.created_at >= start_date,
            Booking.status != "cancelled"
        ).scalar() or 0
        
        return {
            "total_revenue": float(total_revenue),
            "total_bookings": total_bookings,
            "average_fare": float(total_revenue / total_bookings) if total_bookings > 0 else 0
        }
    
    @staticmethod
    def get_popular_routes(db: Session, limit: int = 10) -> List[Dict]:
        """Get most popular routes by booking count"""
        routes = db.query(
            Route.id,
            Route.route_number,
            Route.source,
            Route.destination,
            func.count(Booking.id).label("booking_count")
        ).join(Booking).filter(
            Booking.status != "cancelled"
        ).group_by(Route.id).order_by(
            func.count(Booking.id).desc()
        ).limit(limit).all()
        
        return [
            {
                "route_id": r[0],
                "route_number": r[1],
                "source": r[2],
                "destination": r[3],
                "booking_count": r[4]
            }
            for r in routes
        ]
    
    @staticmethod
    def get_passenger_trends(db: Session, days: int = 30) -> List[Dict]:
        """Get passenger count trends"""
        start_date = datetime.utcnow() - timedelta(days=days)
        
        trends = db.query(
            func.date(Booking.created_at).label("date"),
            func.count(Booking.id).label("count")
        ).filter(
            Booking.created_at >= start_date,
            Booking.status != "cancelled"
        ).group_by(
            func.date(Booking.created_at)
        ).order_by(
            func.date(Booking.created_at)
        ).all()
        
        return [
            {
                "date": str(t[0]),
                "count": t[1]
            }
            for t in trends
        ]
    
    @staticmethod
    def get_dashboard_summary(db: Session) -> Dict:
        """Get overall dashboard summary"""
        total_vehicles = db.query(func.count(Vehicle.id)).scalar() or 0
        total_bookings = db.query(func.count(Booking.id)).filter(
            Booking.status != "cancelled"
        ).scalar() or 0
        total_routes = db.query(func.count(Route.id)).scalar() or 0
        avg_rating = db.query(func.avg(Feedback.rating)).scalar() or 0
        
        today_revenue = db.query(func.sum(Booking.fare)).filter(
            func.date(Booking.created_at) == datetime.utcnow().date(),
            Booking.status != "cancelled"
        ).scalar() or 0
        
        return {
            "total_vehicles": total_vehicles,
            "total_bookings": total_bookings,
            "total_routes": total_routes,
            "average_rating": float(avg_rating),
            "today_revenue": float(today_revenue)
        }
