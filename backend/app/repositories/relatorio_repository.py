from sqlalchemy import and_, func
from sqlalchemy.orm import Session

from app.models.projeto import Projeto
from app.models.tarefa import StatusTarefa, Tarefa
from app.models.usuario import Usuario


class RelatorioRepository:
    """Consultas agregadas usadas nos relatorios."""

    def __init__(self, db: Session):
        self.db = db

    def contagem_pendentes_por_prioridade(self) -> list[tuple]:
        return (
            self.db.query(Tarefa.prioridade, func.count(Tarefa.id))
            .filter(Tarefa.status == StatusTarefa.PENDENTE)
            .group_by(Tarefa.prioridade)
            .all()
        )

    def todos_projetos(self) -> list[Projeto]:
        return self.db.query(Projeto).all()

    def contagem_concluidas_por_usuario(self) -> list[tuple]:
        return (
            self.db.query(Usuario.id, Usuario.nome, func.count(Tarefa.id))
            .outerjoin(Projeto, Projeto.usuario_id == Usuario.id)
            .outerjoin(
                Tarefa,
                and_(Tarefa.projeto_id == Projeto.id, Tarefa.status == StatusTarefa.CONCLUIDA),
            )
            .group_by(Usuario.id, Usuario.nome)
            .all()
        )
