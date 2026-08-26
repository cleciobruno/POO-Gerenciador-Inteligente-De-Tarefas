from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.tarefa import TarefaCreate, TarefaResponse, TarefaStatusUpdate
from app.services.projeto_service import ProjetoService
from app.services.tarefa_service import TarefaService

router = APIRouter(tags=["tarefas"])


@router.get("/projetos/{projeto_id}/tarefas", response_model=list[TarefaResponse])
def listar_tarefas(projeto_id: int, db: Session = Depends(get_db)):
    if ProjetoService(db).buscar_por_id(projeto_id) is None:
        raise HTTPException(status_code=404, detail="Projeto nao encontrado")
    return TarefaService(db).listar_por_projeto(projeto_id)


@router.post("/projetos/{projeto_id}/tarefas", response_model=TarefaResponse, status_code=201)
def criar_tarefa(projeto_id: int, dados: TarefaCreate, db: Session = Depends(get_db)):
    if ProjetoService(db).buscar_por_id(projeto_id) is None:
        raise HTTPException(status_code=404, detail="Projeto nao encontrado")
    return TarefaService(db).criar(projeto_id, dados)


@router.patch("/tarefas/{tarefa_id}/status", response_model=TarefaResponse)
def atualizar_status_tarefa(tarefa_id: int, dados: TarefaStatusUpdate, db: Session = Depends(get_db)):
    service = TarefaService(db)
    tarefa = service.buscar_por_id(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa nao encontrada")
    return service.atualizar_status(tarefa, dados)


@router.delete("/tarefas/{tarefa_id}", status_code=204)
def remover_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    service = TarefaService(db)
    tarefa = service.buscar_por_id(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa nao encontrada")
    service.remover(tarefa)
