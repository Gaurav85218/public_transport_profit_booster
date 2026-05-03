from sqlalchemy.orm import Session
from app.models import Route, Stop
from app.schemas import RouteCreate, RouteUpdate
from typing import List, Optional

class RouteService:
    @staticmethod
    def create_route(db: Session, route: RouteCreate) -> Route:
        """Create a new route with stops"""
        db_route = Route(
            route_number=route.route_number,
            source=route.source,
            destination=route.destination,
            distance=route.distance,
            estimated_duration=route.estimated_duration,
            base_fare=route.base_fare,
            vehicle_id=route.vehicle_id,
            departure_time=route.departure_time,
            arrival_time=route.arrival_time
        )
        db.add(db_route)
        db.flush()
        
        # Add stops
        if route.stops:
            for stop in route.stops:
                db_stop = Stop(
                    route_id=db_route.id,
                    stop_name=stop.stop_name,
                    latitude=stop.latitude,
                    longitude=stop.longitude,
                    stop_order=stop.stop_order,
                    arrival_time=stop.arrival_time
                )
                db.add(db_stop)
        
        db.commit()
        db.refresh(db_route)
        return db_route
    
    @staticmethod
    def get_route(db: Session, route_id: int) -> Optional[Route]:
        """Get route by ID"""
        return db.query(Route).filter(Route.id == route_id).first()
    
    @staticmethod
    def get_all_routes(db: Session, skip: int = 0, limit: int = 100) -> List[Route]:
        """Get all routes with pagination"""
        return db.query(Route).offset(skip).limit(limit).all()
    
    @staticmethod
    def search_routes(db: Session, source: str, destination: str) -> List[Route]:
        """Search routes by source and destination"""
        return db.query(Route).filter(
            Route.source.ilike(f"%{source}%"),
            Route.destination.ilike(f"%{destination}%")
        ).all()
    
    @staticmethod
    def update_route(db: Session, route_id: int, route_update: RouteUpdate) -> Optional[Route]:
        """Update route details"""
        db_route = db.query(Route).filter(Route.id == route_id).first()
        if db_route:
            update_data = route_update.dict(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_route, key, value)
            db.commit()
            db.refresh(db_route)
        return db_route
    
    @staticmethod
    def delete_route(db: Session, route_id: int) -> bool:
        """Delete a route"""
        db_route = db.query(Route).filter(Route.id == route_id).first()
        if db_route:
            db.delete(db_route)
            db.commit()
            return True
        return False
