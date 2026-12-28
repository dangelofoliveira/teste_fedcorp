from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.administradora import Administradora

class Condominio(Base):
    __tablename__="condominio"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[String] = mapped_column(String(255), nullable=False)
    cnpj: Mapped[String] = mapped_column(String(14), nullable=False, unique=True)
    endereco: Mapped[String] = mapped_column(String(255))
    cidade: Mapped[String] = mapped_column(String(150))
    uf: Mapped[String] = mapped_column(String(2))
    administradora_id: Mapped[int] = mapped_column(Integer, ForeignKey("administradora.id", ondelete="RESTRICT"), nullable=False)
    administradora: Mapped["Administradora"] = relationship("Administradora", back_populates="condominios")