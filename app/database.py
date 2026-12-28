import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# carregar variáveis de ambiente do arquivo .env
load_dotenv()

# obter a URL do banco de dados do arquivo .env
DATABASE_URL = os.getenv("DATABASE_URL")

# criar o mecanismo de conexão com o banco de dados
engine = create_engine(DATABASE_URL, echo=True)

# criar uma sessão local para interagir com o banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Função para obter uma sessão de banco de dados.
def get_db():
    db = SessionLocal()
    
    try:
        """ aqui o yield é usado para fornecer a sessão de banco de dados para o contexto do gerenciador de contexto (with statement) """
        yield db
    finally: # o finally garante que a sessão seja fechada após o uso, mesmo que ocorra uma exceção durante a execução do código dentro do bloco with.
        db.close()

