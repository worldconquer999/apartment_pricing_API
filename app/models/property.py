from operator import add
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class Project(Base):
    __tablename__ = "project"
    project_id = Column(Integer, primary_key=True)
    project_name = Column(String)
    sectors = relationship("Sector", back_populates="project")

class Sector(Base):
    __tablename__ = "sectors"
    sector_id = Column(Integer, primary_key=True)
    sector_name = Column(String)
    project_id = Column(Integer, ForeignKey("project.project_id"))
    project = relationship("Project", back_populates="sectors")
    towers = relationship("Tower", back_populates="sector")

class Tower(Base):
    __tablename__ = "tower"
    tower_id = Column(Integer, primary_key=True)
    tower_name = Column(String)
    sector_id = Column(Integer, ForeignKey("sectors.sector_id"))
    sector = relationship("Sector", back_populates="towers")
    floors = relationship("Floor", back_populates="tower")

class Floor(Base):
    __tablename__ = "floors"
    floor_id = Column(Integer, primary_key=True)
    floor_number = Column(Integer)
    tower_id = Column(Integer, ForeignKey("tower.tower_id"))
    tower = relationship("Tower", back_populates="floors")
    apartments = relationship("Apartment", back_populates="floor")

class Apartment(Base):
    __tablename__ = "apartment"
    id = Column(Integer, primary_key=True)
    apartment_number = Column(String)
    layout_type = Column(String)
    address = Column(String)
    floor_id = Column(Integer, ForeignKey("floors.floor_id"))
    floor = relationship("Floor", back_populates="apartments")
    prices = relationship("PropertyPrices", back_populates="apartment")






from pydantic import BaseModel

class SelectProjectRequest(BaseModel):
    project_name: str

class SelectSectorRequest(BaseModel):
    sector_name: str

class SelectTowerRequest(BaseModel):
    tower_name: str

class SelectFloorRequest(BaseModel):
    floor_number: int

class SelectApartmentRequest(BaseModel):
    apartment_number: str



# Response models (list cho bước tiếp theo)
class SectorResponse(BaseModel):
    id: int
    sector_name: str

class TowerResponse(BaseModel):
    id: int
    tower_name: str 

class FloorResponse(BaseModel):
    id: int
    floor_number: int

class ApartmentResponse(BaseModel):
    id: int
    apartment_number: str

class ApartmentDetailResponse(BaseModel):
    id: int
    apartment_number: str
    layout_type: str
    address: str


