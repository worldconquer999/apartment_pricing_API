from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models.property import SelectProjectRequest, SelectSectorRequest, SelectTowerRequest, SelectFloorRequest, SelectApartmentRequest, SectorResponse, TowerResponse, FloorResponse, ApartmentResponse, ApartmentDetailResponse
from models.pricing import PricingRequest, PricingResponse
from services.propert_services import get_sectors_by_project, get_towers_by_sector, get_floors_by_tower, get_apartments_by_floor, get_apartment_details, get_pricing_by_apartment
from fastapi import APIRouter, Depends, HTTPException
router = APIRouter()  # ✅ Đúng


@router.post("/project/", response_model=list[SectorResponse])
def select_project(project: SelectProjectRequest, db: Session = Depends(get_db)):
    try:
        return get_sectors_by_project(db, project.project_name)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/sector/", response_model=list[TowerResponse])
def select_sector(sector: SelectSectorRequest, db: Session = Depends(get_db)):
    try:
        return get_towers_by_sector(db, sector.sector_name)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/tower/", response_model=list[FloorResponse])
def select_tower(tower: SelectTowerRequest, db: Session = Depends(get_db)):
    try:
        return get_floors_by_tower(db, tower.tower_name)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/floor/", response_model=list[ApartmentResponse])
def select_floor(floor: SelectFloorRequest, db: Session = Depends(get_db)):
    try:
        return get_apartments_by_floor(db, floor.floor_number)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/apartment/", response_model=ApartmentDetailResponse)
def select_apartment(apartment: SelectApartmentRequest, db: Session = Depends(get_db)):
    try:
        return get_apartment_details(db, apartment.apartment_number)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/pricing/", response_model=PricingResponse)
def get_pricing(pricing: PricingRequest, db: Session = Depends(get_db)):
    try:
        return get_pricing_by_apartment(db, pricing.id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))