from sqlalchemy import DateTime, ForeignKey, Uuid, String, Integer, func 
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime 
import uuid 
from src.config.db import Base 

class Credentials(Base):
    """
    Modelo de dados das credenciais de acesso e controle dos usuarios
    de forma separada com o intuito de possibilitar maior segurança 
    nos acessos
    """

    __tablename__ = "credentials"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String, nullable=False)
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
        index=True
    )   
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


    # Relationships
    user: Mapped["User"] = relationship(back_populates="credentials") # type: ignore