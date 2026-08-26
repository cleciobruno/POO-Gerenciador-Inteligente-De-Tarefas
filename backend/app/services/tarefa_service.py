from sqlalchemy.orm import Session

from app.models.tarefa import Tarefa
from app.repositories.tarefa_repository import TarefaRepository
from app.schemas.tarefa import TarefaCreate, TarefaStatusUpdate


class TarefaService:
    """Regras de negocio da entidade Tarefa."""

    def __init__(self, db: Session):
        self.repository = TarefaRepository(db)

    def listar_por_projeto(self, projeto_id: int) -> list[Tarefa]:
        return self.repository.listar_por_projeto(projeto_id)

    def buscar_por_id(self, tarefa_id: int) -> Tarefa | None:
        return self.repository.buscar_por_id(tarefa_id)

    def criar(self, projeto_id: int, dados: TarefaCreate) -> Tarefa:
        tarefa = Tarefa(
            titulo=dados.titulo,
            descricao=dados.descricao,
            prioridade=dados.prioridade,
            data_limite=dados.data_limite,
            projeto_id=projeto_id,
        )
        return self.repository.criar(tarefa)

    def atualizar_status(self, tarefa: Tarefa, dados: TarefaStatusUpdate) -> Tarefa:
        tarefa.status = dados.status
        return self.repository.atualizar(tarefa)

    def remover(self, tarefa: Tarefa) -> None:
        self.repository.remover(tarefa)
