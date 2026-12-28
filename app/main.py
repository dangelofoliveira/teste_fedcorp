from fastapi import FastAPI
from app.routers import administradora, condominio, colaborador

app = FastAPI(
    title="Condomínio API", 
    description="API para gerenciamento de condomínios e administradoras", 
    version="1.0.0"
    )

app.include_router(administradora.router)
app.include_router(condominio.router)
app.include_router(colaborador.router)