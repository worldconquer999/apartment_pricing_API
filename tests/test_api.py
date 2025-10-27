from fastapi.testclient import TestClient
import pytest

# Fixture client từ conftest.py
def test_select_project(client):
    response = client.post("/v1/project/", json={"project_name": "Project A"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1  # Chỉ có 1 sector trong dữ liệu fake
    assert data[0]["sector_name"] == "Sector A"

def test_select_sector(client):
    response = client.post("/v1/sector/", json={"sector_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1  # Chỉ có 1 tower trong dữ liệu fake
    assert data[0]["tower_name"] == "Tower 1"

def test_select_tower(client):
    response = client.post("/v1/tower/", json={"tower_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1  # Chỉ có 1 floor trong dữ liệu fake
    assert data[0]["floor_number"] == 1

def test_select_floor(client):
    response = client.post("/v1/floor/", json={"floor_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1  # Chỉ có 1 property trong dữ liệu fake
    assert data[0]["apartment_number"] == "A1-101"

def test_select_apartment(client):
    response = client.post("/v1/apartment/", json={"apartment_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["apartment_number"] == "A1-101"

def test_get_pricing(client):
    response = client.post("/v1/pricing/", json={"apartment_id": 1})
    assert response.status_code == 200
    data = response.json()
    assert data["price"] == 5000000.00
    assert data["updated_at"] == "2025-10-23T05:00:00"

# Test lỗi
def test_select_project_not_found(client):
    response = client.post("/v1/project/", json={"project_name": "Unknown Project"})
    assert response.status_code == 404
    assert response.json()["detail"] == "Project not found"