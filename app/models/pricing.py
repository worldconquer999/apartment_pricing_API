from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship


from models.property import Base

class PropertyPrices(Base):
    __tablename__ = "property_prices"
    id = Column(Integer, primary_key=True)
    apartment_id = Column(Integer, ForeignKey("apartment.id"))
    unit_price = Column(Float)
    appraised_price = Column(Float)
    updated_at = Column(DateTime)
    apartment = relationship("Apartment", back_populates="prices")

    
class PricingRequest(BaseModel):
    project_name: str
    sector_name: str
    tower_name: str
    floor_number: int
    apartment_number: int

class PricingResponse(BaseModel):
    unit_price: float
    appraised_price: float
    updated_at: str  # Hoặc datetime