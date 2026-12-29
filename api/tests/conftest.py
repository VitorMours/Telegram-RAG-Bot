from src.config.db import Base
from fastapi.testclient import TestClient 
import pytest 
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker, Session
from src.app import app

@pytest.fixture 
def client():
    yield TestClient(app)


@pytest.fixture 
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session: Session = SessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()
        engine.dispose()
