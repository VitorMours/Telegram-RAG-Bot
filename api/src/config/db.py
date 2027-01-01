from sqlalchemy import String 
from fastapi import Depends 
from typing import Annotated 
from sqlalchemy import create_engine
from src.config import get_settings
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

engine = create_engine(get_settings().database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass


def get_session() -> Session: # type: ignore
    with SessionLocal() as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]
