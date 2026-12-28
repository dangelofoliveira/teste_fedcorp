from pydantic import BaseModel, ConfigDict
from datetime import datetime

from app.schemas.condominio import CondominioResponse
from app.schemas.colaborador import ColaboradorResponse

class AdministradoraCreate(BaseModel):
    razao_social: str 
    cnpj: str 
    email: str | None 
    telefone: str | None 

class AdministradoraUpdate(BaseModel):
    razao_social: str 
    email: str | None 
    telefone: str | None 

class AdministradoraResponse(BaseModel):
    id: int
    razao_social: str 
    cnpj: str 
    email: str | None 
    telefone: str | None 
    data_cadastro: datetime 

    model_config = ConfigDict(from_attributes=True)

class AdministradoraDetalhes(AdministradoraResponse):
    condominios: list[CondominioResponse]
    colaboradores: list[ColaboradorResponse]