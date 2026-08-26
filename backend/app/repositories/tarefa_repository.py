from sqlalchemy.orm import Session

from app.models.tarefa import Tarefa


class TarefaRepository:
    """Encapsula o acesso a dados da entidade Tarefa."""

    def __init__(self, db: Session):
        self.db = db

    def listar_por_projeto(self, projeto_id: int) -> list[Tarefa]:
        return self.db.query(Tarefa).filter(Tarefa.projeto_id == projeto_id).all()

    def buscar_por_id(self, tarefa_id: int) -> Tarefa | None:
        return self.db.query(Tarefa).filter(Tarefa.id == tarefa_id).first()

    def criar(self, tarefa: Tarefa) -> Tarefa:
        self.db.add(tarefa)
        self.db.commit()
        self.db.refresh(tarefa)
        return tarefa

    def atualizar(self, tarefa: Tarefa) -> Tarefa:
        self.db.commit()
        self.db.refresh(tarefa)
        return tarefa

    def remover(self, tarefa: Tarefa) -> None:
        self.db.delete(tarefa)
        self.db.commit()
