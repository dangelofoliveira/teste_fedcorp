from app.models.base import Base
from sqlalchemy import Integer, String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.colaborador import Colaborador
    from app.models.condominio import Condominio



class Administradora(Base):
    __tablename__="administradora"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    razao_social: Mapped[String] = mapped_column(String(255), nullable=False)
    cnpj: Mapped[String] = mapped_column(String(14), nullable=False, unique=True)
    email: Mapped[String] = mapped_column(String(255))
    telefone: Mapped[String] = mapped_column(String(11))
    data_cadastro: Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now())
    condominios: Mapped[list["Condominio"]] = relationship("Condominio", back_populates="administradora")
    colaboradores: Mapped[list["Colaborador"]] = relationship("Colaborador", back_populates="administradora")