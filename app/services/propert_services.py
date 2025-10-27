from sqlalchemy.orm import Session
from models.property import Project, Sector, Tower, Floor, Apartment
from models.pricing import PropertyPrices
from fastapi import HTTPException

def get_sectors_by_project(db: Session, project_name: str):
    project = db.query(Project).filter(Project.project_name == project_name).first()
    if not project:
        raise ValueError("Project not found")
    return [{"id": s.sector_id, "sector_name": s.sector_name} for s in project.sectors]

def get_towers_by_sector(db: Session, sector_name: str):
    sector = db.query(Sector).filter(Sector.sector_name == sector_name).first()
    if not sector:
        raise ValueError("Sector not found")
    return [{"id": t.tower_id, "tower_name": t.tower_name} for t in sector.towers]

def get_floors_by_tower(db: Session, tower_name: str):
    tower = db.query(Tower).filter(Tower.tower_name == tower_name).first()
    if not tower:
        raise ValueError("Tower not found")
    return [{"id": f.floor_id, "floor_number": f.floor_number} for f in tower.floors]

def get_apartments_by_floor(db: Session, floor_number: int):
    floor = db.query(Floor).filter(Floor.floor_number == floor_number).first()
    if not floor:
        raise ValueError("Floor not found")
    return [{"id": a.id, "apartment_number": a.apartment_number} for a in floor.apartments]

def get_apartment_details(db: Session, apartment_number: str):
    apartment = db.query(Apartment).filter(Apartment.apartment_number == apartment_number).first()
    if not apartment:
        raise ValueError("Apartment not found")
    return {"id": apartment.id, "apartment_number": apartment.apartment_number, "layout_type" : apartment.layout_type, "address": apartment.address}  # Có thể mở rộng

def get_pricing_by_apartment(db: Session, req: PropertyPrices):
    price = (
        db.query(PropertyPrices)
        .join(Apartment, PropertyPrices.apartment_id == Apartment.id)
        .join(Floor, Apartment.floor_id == Floor.floor_id)
        .join(Tower, Floor.tower_id == Tower.tower_id)
        .join(Sector, Tower.sector_id == Sector.sector_id)
        .join(Project, Sector.project_id == Project.project_id)
        .filter(
            Project.project_name == req.project_name,
            Sector.sector_name == req.sector_name,
            Tower.tower_name == req.tower_name,
            Floor.floor_number == req.floor_number,
            Apartment.apartment_number == req.apartment_number,
        )
        .order_by(PropertyPrices.updated_at.desc())
        .first()
    )

    if not price:
        raise HTTPException(status_code=404, detail="Pricing not found")

    return {
        "unit_price": price.unit_price,
        "appraised_price": price.appraised_price,
        "updated_at": price.updated_at.isoformat()
    }