import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db

# Tạo engine và session cho test (in-memory SQLite)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override get_db để dùng session test
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# Fixture cho TestClient
@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

# Fixture để tạo dữ liệu test
@pytest.fixture(scope="module")
def setup_database():
    from app.models.property import Base, Project, Sector, Tower, Floor, Property, PropertyPrices
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()

    # Chèn dữ liệu fake
    project = Project(project_name="Project A", description="Test project", investor="Test Corp", num_subzones=1, num_blocks=2, num_properties=10, start_date="2023-01-01", completion_date="2026-01-01", area=1000.00, land_sheet="LS001", land_plot="LP001", alley_faces=1, frontage_faces=2)
    db.add(project)
    db.flush()

    sector = Sector(project_id=project.id, sector_name="Sector A", description="Test sector", num_building=2, sector_area=500.00)
    db.add(sector)
    db.flush()

    tower = Tower(tower_name="Tower 1", sector_id=sector.id)
    db.add(tower)
    db.flush()

    floor = Floor(floor_number=1, tower_id=tower.id)
    db.add(floor)
    db.flush()

    property_data = Property(property_number="A1-101", property_type="Apartment", apartment_type="2BR", project_id=project.id, sector_id=sector.id, tower_id=tower.id, floor_id=floor.id, ward_code="W001", district_code="D001", city_code="C001", ward_name="Ward 1", district_name="District 1", city_name="City 1", address="123 Main St", address_line1="123 Main St", address_line2="Apt 101", usable_area=80.5, gross_area=90.0, has_construction=True, direction="North", balcony=True, loggia=False, view="City", investor="Test Corp", price_update_checkpoint="2025-10-23 05:00:00", image_list='{"img1.jpg"}', is_house_project=False, is_primary=True, k_factor_upper_limit=1.2, longitude=106.123, latitude=10.456, kitchen_rooms=1, living_rooms=1, bedrooms=2, bathrooms=2, tower="Tower 1", transaction_status="Available", coordinates='{"lat": 10.456, "lng": 106.123}', street_position="Main St", corner_position=False, appendix_reference="Ref001", other_factors="Good view", alley_faces=1, frontage_faces=2, description="Test apartment", approval_date="2023-01-01", image_group="Group1", lands='{"land1": "100m2"}', unit_price=5000000.00, appraised_price=4800000.00, opening_price=4900000.00, value_after_furnishing=5200000.00, price_status="Active")
    db.add(property_data)
    db.flush()

    price = PropertyPrices(apartment_id=property_data.id, price=5000000.00, updated_at="2025-10-23 05:00:00")
    db.add(price)
    db.commit()

    yield
    Base.metadata.drop