from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import VehicleCreate, VehicleUpdate, VehicleResponse
from app.services import VehicleService
from typing import List

router = APIRouter(prefix="/vehicles", tags=["vehicles"])

@router.post("/", response_model=VehicleResponse)
def create_vehicle(vehicle: VehicleCreate, db: Session = Depends(get_db)):
    """Create a new vehicle"""
    return VehicleService.create_vehicle(db, vehicle)

@router.get("/", response_model=List[VehicleResponse])
def get_vehicles(skip: int = Query(0), limit: int = Query(100), db: Session = Depends(get_db)):
    """Get all vehicles"""
    return VehicleService.get_all_vehicles(db, skip, limit)

@router.get("/active", response_model=List[VehicleResponse])
def get_active_vehicles(db: Session = Depends(get_db)):
    """Get all active vehicles"""
    return VehicleService.get_active_vehicles(db)

@router.get("/{vehicle_id}", response_model=VehicleResponse)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    """Get vehicle by ID"""
    vehicle = VehicleService.get_vehicle(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.put("/{vehicle_id}", response_model=VehicleResponse)
def update_vehicle(vehicle_id: int, vehicle_update: VehicleUpdate, db: Session = Depends(get_db)):
    """Update vehicle details"""
    vehicle = VehicleService.update_vehicle(db, vehicle_id, vehicle_update)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.delete("/{vehicle_id}")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    """Delete a vehicle"""
    success = VehicleService.delete_vehicle(db, vehicle_id)
    if not success:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return {"message": "Vehicle deleted successfully"}
