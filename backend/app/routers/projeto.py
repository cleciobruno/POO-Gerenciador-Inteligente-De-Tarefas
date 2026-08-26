from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.projeto import ProjetoCreate, ProjetoResponse
from app.services.projeto_service import ProjetoService

router = APIRouter(prefix="/projetos", tags=["projetos"])


@router.get("", response_model=list[ProjetoResponse])
def listar_projetos(usuario_id: int = Query(...), db: Session = Depends(get_db)):
    service = ProjetoService(db)
    return service.listar_por_usuario(usuario_id)


@router.post("", response_model=ProjetoResponse, status_code=201)
def criar_projeto(dados: ProjetoCreate, db: Session = Depends(get_db)):
    service = ProjetoService(db)
    return service.criar(dados)


@router.delete("/{projeto_id}", status_code=204)
def remover_projeto(projeto_id: int, db: Session = Depends(get_db)):
    service = ProjetoService(db)
    projeto = service.buscar_por_id(projeto_id)
    if projeto is None:
        raise HTTPException(status_code=404, detail="Projeto nao encontrado")
    service.remover(projeto)
