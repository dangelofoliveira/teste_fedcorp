from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from sqlalchemy import Integer, String, DateTime, func, ForeignKey

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.administradora import Administradora

class Colaborador(Base):
    __tablename__="colaborador"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[String] = mapped_column(String(255), nullable=False)
    cpf: Mapped[String] = mapped_column(String(11), nullable=False, unique=True)
    email: Mapped[String] = mapped_column(String(255))
    cargo: Mapped[String] = mapped_column(String(255))
    data_admissao: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    administradora_id: Mapped[int] = mapped_column(Integer, ForeignKey("administradora.id", ondelete="RESTRICT"), nullable=False)
    administradora: Mapped["Administradora"] = relationship("Administradora", back_populates="colaboradores")