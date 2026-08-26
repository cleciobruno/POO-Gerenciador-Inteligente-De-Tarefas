from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioLogin, UsuarioResponse
from app.services.usuario_service import (
    CredenciaisInvalidasError,
    EmailJaCadastradoError,
    UsuarioService,
)

router = APIRouter(prefix="/usuarios", tags=["usuarios"])


@router.get("", response_model=list[UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.listar()


@router.get("/{usuario_id}", response_model=UsuarioResponse)
def buscar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    usuario = service.buscar_por_id(usuario_id)
    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")
    return usuario


@router.post("", response_model=UsuarioResponse, status_code=201)
def cadastrar_usuario(dados: UsuarioCreate, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        return service.cadastrar(dados)
    except EmailJaCadastradoError as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@router.post("/login", response_model=UsuarioResponse)
def login(dados: UsuarioLogin, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        return service.autenticar(dados)
    except CredenciaisInvalidasError as erro:
        raise HTTPException(status_code=401, detail=str(erro))
