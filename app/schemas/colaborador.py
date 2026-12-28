from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ColaboradorCreate(BaseModel):
    nome: str 
    cpf: str 
    email: str | None 
    cargo: str | None
    data_admissao: datetime
    administradora_id: int

class ColaboradorUpdate(BaseModel):
    nome: str 
    email: str | None
    cargo: str | None

class ColaboradorResponse(BaseModel):
    id: int
    nome: str 
    cpf: str 
    email: str | None 
    cargo: str | None 
    data_admissao: datetime
    administradora_id: int
    
    model_config = ConfigDict(from_attributes=True)