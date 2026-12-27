from fastapi.testclient import TestClient 
import pytest 
from src.app import app

@pytest.fixture 
def client():
    yield TestClient(app)
