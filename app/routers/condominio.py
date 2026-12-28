from fastapi import APIRouter, Depends, HTTPException, Path

from typing import Annotated

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.condominio import Condominio
from app.models.response_error import response_error
from app.schemas.condominio import CondominioCreate
from app.schemas.condominio import CondominioUpdate
from app.schemas.condominio import CondominioResponse

from http import HTTPStatus as http_status

router = APIRouter(
    prefix="/condominios",
    tags=["Condominios"]
)

# Listar todos os condominios
@router.get("/", status_code=http_status.OK, response_model=list[CondominioResponse])
def listar_condomininos(db: Session = Depends(get_db)):
    """
        Lista todos os condominios cadastrados.
        
        Returns:
        + 200: Uma lista de objetos Condominio.
        + 500: Um objeto de erro caso ocorra uma exceção ao listar.
    """

    try:
        statement = select(Condominio)
        condominios = db.scalars(statement).all()
        return condominios
    except Exception as e:
        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR, 
            detail=str(e), 
            mensagem_erro="Erro ao listar condominios.", 
            dados=None
        )
        
        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR, 
            detail=erro.retorna_dicionario()
        )

# Obter um condominio pelo ID
@router.get("/{id}", status_code=http_status.OK, response_model=CondominioResponse)
def obter_condominio_por_id(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Obtem um condominio pelo ID.
        
        Returns:
        + 200: Um objeto Condominio.
        + 404: Um objeto de erro caso a condominio não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter um condominio.
    """

    try:
        statement = select(Condominio).where(Condominio.id == id)
        condominio = db.scalars(statement).first()
        
        if condominio is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Condominio não encontrado",
                mensagem_erro="Nenhum condominio encontrado com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        return condominio
    except HTTPException:
        raise
    except Exception as e:
        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao obter condominio.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )
 
# Cadastrar um novo condominio
@router.post("/", status_code=http_status.CREATED, response_model=CondominioResponse)
def criar_condominio(condominio: CondominioCreate, db: Session = Depends(get_db)):
    """
        Cadastra uma novo condominio no banco de dados.
            
        Returns:
        + 201: O objeto Condominio que fora cadastrado.
        + 500: Um objeto de erro caso ocorra uma exceção ao cadastrar.
    """

    try:
        novo_condominio = Condominio(
            nome=condominio.nome,
            cnpj=condominio.cnpj,
            endereco=condominio.endereco,
            cidade=condominio.cidade,
            uf=condominio.uf.upper(),
            administradora_id=condominio.administradora_id
        )

        db.add(novo_condominio)
        db.commit()
        db.refresh(novo_condominio)

        return novo_condominio
    except Exception as e:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao cadastrar condominio.",
            dados={}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )

# Atualizar informações de um condominio
@router.put("/{id}", status_code=http_status.OK, response_model=CondominioResponse)
def atualizar_condominio(id: Annotated[int, Path(gt=0)], condominio: CondominioUpdate, db: Session = Depends(get_db)):
    """
        Atualiza um condominio pelo ID.
        
        Returns:
        + 202: O objeto condominio que fora atualizado.
        + 404: Um objeto de erro caso a condominio não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter um condominio.
    """

    try:
        statement = select(Condominio).where(Condominio.id == id)
        condominio_existente = db.scalars(statement).first()
        
        if condominio_existente is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="Condominio não encontrado",
                mensagem_erro="Nenhum condominio encontrado com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )

        condominio_existente.nome = condominio.nome
        condominio_existente.endereco = condominio.endereco
        condominio_existente.cidade = condominio.cidade
        condominio_existente.uf = condominio.uf.upper()

        db.commit()
        db.refresh(condominio_existente)

        return condominio_existente
    except HTTPException:
        db.rollback()        
        raise
    except Exception as e:
        db.rollback()

        erro = response_error(
            codigo_erro=http_status.INTERNAL_SERVER_ERROR,
            detail=str(e),
            mensagem_erro="Erro ao obter condominio.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )

# Deletar informações da condominio 
@router.delete("/{id}", status_code=http_status.NO_CONTENT)
def deletar_condominio(id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)):
    """
        Apaga um condominio pelo ID.
        
        Returns:
        + 202: O objeto condominio que fora deletado do banco.
        + 404: Um objeto de erro caso a condominio não seja encontrada.
        + 500: Um objeto de erro caso ocorra uma exceção ao obter a condominio.
    """

    try:
        statement = select(Condominio).where(Condominio.id == id)
        condominio_existente = db.scalars(statement).first()
        
        if condominio_existente is None:
            erro = response_error(
                codigo_erro=http_status.NOT_FOUND,
                detail="condominio não encontrado",
                mensagem_erro="Nenhum condominio encontrado com o ID fornecido.",
                dados={"id": id}
            )

            raise HTTPException(
                status_code=http_status.NOT_FOUND, 
                detail=erro.retorna_dicionario()
            )


        db.delete(condominio_existente)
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
            mensagem_erro="Erro ao obter condominio.",
            dados={"id": id}
        )

        raise HTTPException(
            status_code=http_status.INTERNAL_SERVER_ERROR,
            detail=erro.retorna_dicionario()
        )