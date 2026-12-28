from fastapi import APIRouter, Depends, HTTPException, Path

from typing import Annotated

from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.colaborador import Colaborador
from app.models.response_error import response_error
from app.schemas.colaborador import ColaboradorCreate
from app.schemas.colaborador import ColaboradorUpdate
from app.schemas.colaborador import ColaboradorResponse

from http import HTTPStatus as http_status

router = APIRouter(
    prefix="/colaboradores",
    tags=["Colaboradores"]
)

# Listar todos os colaboradores
@router.get("/", status_code=http_status.OK, response_model=list[ColaboradorResponse])
def listar_colaboradores(db: Session = Depends(get_db)):
    """
        Listar todos os colaboradores cadastrados no banco de dados.

        Returns:
        +   200: Uma Lista de Objetos colaborador.
        +   500: Um objeto de erro caso ocorra uma exceção ao listar.        
    """

    try:
        statement = select(Colaborador)
        colaboradores = db.scalars(statement).all()
        return colaboradores
    except Exception as e:
        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR, 
            detail=str(e), 
            mensagem_erro="Erro ao listar colaboradores.", 
            dados=None
        )
        
        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR, 
            detail=erro.retorna_dicionario()
        )

# Lista colaborador por ID
@router.get("/{id}", status_code=http_status.OK, response_model=ColaboradorResponse)
def obter_colaborador_por_id(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Obtem um colaborador pelo ID.
        
        Returns:
        + 200: Um objeto Colaborador.
        + 404: Um objeto de erro caso o colaborador não seja encontrado.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter o colaborador.
    """

    try:
        statement = select(Colaborador).where(Colaborador.id == id)
        colaborador = db.scalars(statement).first()
        
        if colaborador is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Colaborador não encontrado",
                mensagem_erro="Nenhum colaborador encontrado com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        return colaborador
    except HTTPException:
        raise
    except Exception as e:
        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao obter colaborador.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )

# Cadastrar um colaborador
@router.post("/", status_code=http_status.CREATED, response_model=ColaboradorResponse)
def criar_colaborador(colaborador: ColaboradorCreate, db: Session = Depends(get_db)):
    """
        Cadastra um novo colaborador no banco de dados.
            
        Returns:
        + 201: O objeto Colaborador que fora cadastrado.
        + 500: Um objeto de erro caso ocorra uma exceção ao cadastrar.
    """

    try:
        novo_colaborador = Colaborador(
            nome = colaborador.nome,
            cpf = colaborador.cpf,
            email = colaborador.email,
            cargo = colaborador.cargo,
            data_admissao = colaborador.data_admissao,
            administradora_id = colaborador.administradora_id
        )
 
        db.add(novo_colaborador)
        db.commit()
        db.refresh(novo_colaborador)

        return novo_colaborador
    except Exception as e:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao cadastrar colaborador.",
            dados={}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )

# Atualizar dados de um colaborador
@router.put("/{id}", status_code=http_status.OK, response_model=ColaboradorResponse)
def atualizar_colaborador(id: Annotated[int, Path(gt=0)], colaborador: ColaboradorUpdate, db: Session = Depends(get_db)):
    """
        Obtem uma administradora pelo ID.
        
        Returns:
        + 202: O objeto Administradora que fora atualizado.
        + 404: Um objeto de erro caso a administradora não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a administradora.
    """

    try:
        statement = select(Colaborador).where(Colaborador.id == id)
        colaborador_existente = db.scalars(statement).first()
        
        if colaborador_existente is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Colaborador não encontrado",
                mensagem_erro="Nenhumo colaborador encontrado com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        colaborador_existente.nome = colaborador.nome
        colaborador_existente.email = colaborador.email
        colaborador_existente.cargo = colaborador.cargo

        db.commit()
        db.refresh(colaborador_existente)

        return colaborador_existente
    except HTTPException:
        db.rollback()        
        raise
    except Exception as e:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao obter administradora.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )

# Deletar um colaborador
@router.delete("/{id}", status_code=http_status.NO_CONTENT)
def criar_colaborador(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Apaga um colaborador pelo ID.
        
        Returns:
        + 202: O objeto Colaborador que fora deletado do banco.
        + 404: Um objeto de erro caso a colaborador não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a Colaborador.
    """

    try:
        statement = select(Colaborador).where(Colaborador.id == id)
        colaborador_existente = db.scalars(statement).first()
        
        if colaborador_existente is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Colaborador não encontrado",
                mensagem_erro="Nenhum colaborador encontrado com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        db.delete(colaborador_existente)
        db.commit()

        return None
    except HTTPException:
        db.rollback()        
        raise
    except Exception as e:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao obter colaborador.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )