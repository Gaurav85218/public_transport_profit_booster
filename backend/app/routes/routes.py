from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import RouteCreate, RouteUpdate, RouteResponse
from app.services import RouteService
from typing import List

router = APIRouter(prefix="/routes", tags=["routes"])

@router.post("/", response_model=RouteResponse)
def create_route(route: RouteCreate, db: Session = Depends(get_db)):
    """Create a new route"""
    return RouteService.create_route(db, route)

@router.get("/", response_model=List[RouteResponse])
def get_routes(skip: int = Query(0), limit: int = Query(100), db: Session = Depends(get_db)):
    """Get all routes"""
    return RouteService.get_all_routes(db, skip, limit)

@router.get("/search", response_model=List[RouteResponse])
def search_routes(source: str = Query(...), destination: str = Query(...), db: Session = Depends(get_db)):
    """Search routes by source and destination"""
    return RouteService.search_routes(db, source, destination)

@router.get("/{route_id}", response_model=RouteResponse)
def get_route(route_id: int, db: Session = Depends(get_db)):
    """Get route by ID"""
    route = RouteService.get_route(db, route_id)
    if not route:
        raise HTTPException(status_code=404, detail="Route not found")
    return route

@router.put("/{route_id}", response_model=RouteResponse)
def update_route(route_id: int, route_update: RouteUpdate, db: Session = Depends(get_db)):
    """Update route details"""
    route = RouteService.update_route(db, route_id, route_update)
    if not route:
        raise HTTPException(status_code=404, detail="Route not found")
    return route

@router.delete("/{route_id}")
def delete_route(route_id: int, db: Session = Depends(get_db)):
    """Delete a route"""
    success = RouteService.delete_route(db, route_id)
    if not success:
        raise HTTPException(status_code=404, detail="Route not found")
    return {"message": "Route deleted successfully"}
