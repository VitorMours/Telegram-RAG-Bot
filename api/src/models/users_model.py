from sqlalchemy import ForeignKey, String, Integer, Table, Column, Numeric, func, DateTime, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import uuid
from src.config.db import Base

class User(Base):
    """
    Modelo dos dados do usuario par aarmazenar informacoes dele 
    de forma a deixar separado dos dados das credenciais
    """
    
    __tablename__="users"
    
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    first_name: Mapped[str] = mapped_column(String(60), nullable=False) 
    last_name: Mapped[str] = mapped_column(String(60), nullable=True)
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(), 
        nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        onupdate=func.now()
    )

    # Relationship
    credentials: Mapped["Credentials"] = relationship( # type: ignore
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # Properties 

    @property
    def full_name(self) -> str:
        if self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.first_name