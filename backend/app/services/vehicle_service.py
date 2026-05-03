from sqlalchemy.orm import Session
from app.models import Vehicle
from app.schemas import VehicleCreate, VehicleUpdate
from typing import List, Optional

class VehicleService:
    @staticmethod
    def create_vehicle(db: Session, vehicle: VehicleCreate) -> Vehicle:
        """Create a new vehicle"""
        db_vehicle = Vehicle(**vehicle.dict())
        db.add(db_vehicle)
        db.commit()
        db.refresh(db_vehicle)
        return db_vehicle
    
    @staticmethod
    def get_vehicle(db: Session, vehicle_id: int) -> Optional[Vehicle]:
        """Get vehicle by ID"""
        return db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    
    @staticmethod
    def get_all_vehicles(db: Session, skip: int = 0, limit: int = 100) -> List[Vehicle]:
        """Get all vehicles with pagination"""
        return db.query(Vehicle).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_vehicle(db: Session, vehicle_id: int, vehicle_update: VehicleUpdate) -> Optional[Vehicle]:
        """Update vehicle details"""
        db_vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
        if db_vehicle:
            update_data = vehicle_update.dict(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_vehicle, key, value)
            db.commit()
            db.refresh(db_vehicle)
        return db_vehicle
    
    @staticmethod
    def delete_vehicle(db: Session, vehicle_id: int) -> bool:
        """Delete a vehicle"""
        db_vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
        if db_vehicle:
            db.delete(db_vehicle)
            db.commit()
            return True
        return False
    
    @staticmethod
    def get_active_vehicles(db: Session) -> List[Vehicle]:
        """Get all active vehicles"""
        return db.query(Vehicle).filter(Vehicle.status == "active").all()
