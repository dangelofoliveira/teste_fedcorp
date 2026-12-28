from pydantic import BaseModel, ConfigDict

class CondominioCreate(BaseModel):
    nome: str
    cnpj: str
    endereco: str
    cidade: str
    uf: str
    administradora_id: int

class CondominioUpdate(BaseModel):
    nome: str
    endereco: str | None 
    cidade: str | None
    uf: str | None

class CondominioResponse(BaseModel):
    id: int
    nome: str 
    cnpj: str 
    endereco: str | None 
    cidade: str | None 
    uf: str | None
    administradora_id: int 
    
    model_config = ConfigDict(from_attributes=True)