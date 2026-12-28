from fastapi import APIRouter, Depends, HTTPException, Path

from typing import Annotated

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.administradora import Administradora

from app.models.response_error import response_error
from app.schemas.administradora import AdministradoraCreate
from app.schemas.administradora import AdministradoraUpdate
from app.schemas.administradora import AdministradoraResponse
from app.schemas.administradora import AdministradoraDetalhes

from http import HTTPStatus as http_status

router = APIRouter(
    prefix="/administradoras",
    tags=["Administradoras"]
)

# Listar todas as administradoras
@router.get("/", status_code=http_status.OK, response_model=list[AdministradoraResponse])
def listar_administradoras(db: Session = Depends(get_db)):
    """
        Lista todas as administradoras cadastradas.
        
        Returns:
        + 200: Uma lista de objetos Administradora.
        + 500: Um objeto de erro caso ocorra uma exceção ao listar.
    """

    try:
        statement = select(Administradora)
        administradoras = db.scalars(statement).all()
        return administradoras
    except Exception as e:
        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR, 
            detail=str(e), 
            mensagem_erro="Erro ao listar administradoras.", 
            dados=None
        )
        
        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR, 
            detail=erro.retorna_dicionario()
        )

# Obter uma administradora pelo ID
@router.get("/{id}", status_code=http_status.OK, response_model=AdministradoraResponse)
def obter_administradora_por_id(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Obtem uma administradora pelo ID.
        
        Returns:
        + 200: Um objeto Administradora.
        + 404: Um objeto de erro caso a administradora não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a administradora.
    """

    try:
        statement = select(Administradora).where(Administradora.id == id)
        administradora = db.scalars(statement).first()
        
        if administradora is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Administradora não encontrada",
                mensagem_erro="Nenhuma administradora encontrada com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        return administradora
    except HTTPException:
        raise
    except Exception as e:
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

#Listar uma administradora pelo ID com os condominios e colaboradores vinculados
@router.get("/{id}/detalhes", status_code=http_status.OK, response_model=AdministradoraDetalhes)
def obter_administradora_por_id_detalhes(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Obtem uma administradora pelo ID com os condominios e colaboradores vinculados.
        
        Returns:
        + 200: Um objeto Administradora com os condominios e colaboradores vinculados.
        + 404: Um objeto de erro caso a administradora não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a administradora.
    """

    try:
        statement = (
            select(Administradora)
            .options(
                selectinload(Administradora.condominios),
                selectinload(Administradora.colaboradores)
                )
            .where(Administradora.id == id)
        )

        administradora = db.scalars(statement).first()
        
        if administradora is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Administradora não encontrada",
                mensagem_erro="Nenhuma administradora encontrada com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        return administradora
    except HTTPException:
        raise
    except Exception as e:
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

# Cadastrar uma nova Administradora
@router.post("/", status_code=http_status.CREATED, response_model=AdministradoraResponse)
def criar_administradora(administradora: AdministradoraCreate, db: Session = Depends(get_db)):
    """
        Cadastra uma nova administradora no banco de dados.
            
        Returns:
        + 201: O objeto Administradora que fora cadastrado.
        + 500: Um objeto de erro caso ocorra uma exceção ao cadastrar.
    """

    try:
        nova_administradora = Administradora(
            cnpj=administradora.cnpj,
            razao_social=administradora.razao_social,
            email=administradora.email,
            telefone=administradora.telefone
        )

        db.add(nova_administradora)
        db.commit()
        db.refresh(nova_administradora)

        return nova_administradora
    except IntegrityError:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.CONFLICT,
            detail="CNPJ já cadastrado.",
            mensagem_erro="Já existe uma administradora cadastrada com este CNPJ.",
            dados={"cnpj": administradora.cnpj}
        )

        raise HTTPException(
            status_code=http_status.CONFLICT,
            detail=erro.retorna_dicionario()
        )
    except Exception as e:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao cadastrar administradora.",
            dados={}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )

# Atualizar informações de uma Administradora
@router.put("/{id}", status_code=http_status.OK, response_model=AdministradoraResponse)
def atualizar_administradora(id: Annotated[int, Path(gt=0)], administradora: AdministradoraUpdate, db: Session = Depends(get_db)):
    """
        Obtem uma administradora pelo ID.
        
        Returns:
        + 202: O objeto Administradora que fora atualizado.
        + 404: Um objeto de erro caso a administradora não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a administradora.
    """

    try:
        statement = select(Administradora).where(Administradora.id == id)
        administradora_existente = db.scalars(statement).first()
        
        if administradora_existente is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Administradora não encontrada",
                mensagem_erro="Nenhuma administradora encontrada com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        administradora_existente.razao_social = administradora.razao_social
        administradora_existente.email = administradora.email
        administradora_existente.telefone = administradora.telefone

        db.commit()
        db.refresh(administradora_existente)

        return administradora_existente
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

# Deletar informações da Administradora 
@router.delete("/{id}", status_code=http_status.NO_CONTENT)
def deletar_administradora(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Apaga uma administradora pelo ID.
        
        Returns:
        + 202: O objeto Administradora que fora deletado do banco.
        + 404: Um objeto de erro caso a administradora não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a administradora.
    """

    try:
        statement = select(Administradora).where(Administradora.id == id)
        administradora_existente = db.scalars(statement).first()
        
        if administradora_existente is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Administradora não encontrada",
                mensagem_erro="Nenhuma administradora encontrada com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )


        db.delete(administradora_existente)
        db.commit()

        return None
    except HTTPException:
        db.rollback()        
        raise
    except IntegrityError:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.CONFLICT,
            detail="Não foi possível excluir a administradora.",
            mensagem_erro="Existem condomínios ou colaboradores vinculados a esta administradora.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.CONFLICT,
            detail=erro.retorna_dicionario()
        )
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