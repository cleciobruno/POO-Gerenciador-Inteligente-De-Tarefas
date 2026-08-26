from sqlalchemy.orm import Session

from app.models.tarefa import Prioridade
from app.repositories.relatorio_repository import RelatorioRepository


class RelatorioService:
    """Monta o relatorio geral a partir das consultas agregadas."""

    def __init__(self, db: Session):
        self.repository = RelatorioRepository(db)

    def gerar(self) -> dict:
        pendentes_por_prioridade = {prioridade.value: 0 for prioridade in Prioridade}
        for prioridade, total in self.repository.contagem_pendentes_por_prioridade():
            pendentes_por_prioridade[Prioridade(prioridade).value] = total

        projetos_ordenados = sorted(
            self.repository.todos_projetos(),
            key=lambda projeto: projeto.percentual_conclusao,
            reverse=True,
        )
        projetos_por_percentual_conclusao = [
            {
                "projeto_id": projeto.id,
                "nome": projeto.nome,
                "total_tarefas": projeto.total_tarefas,
                "tarefas_concluidas": projeto.tarefas_concluidas,
                "percentual_conclusao": projeto.percentual_conclusao,
            }
            for projeto in projetos_ordenados
        ]

        tarefas_concluidas_por_usuario = [
            {"usuario_id": usuario_id, "nome": nome, "total_concluidas": total}
            for usuario_id, nome, total in self.repository.contagem_concluidas_por_usuario()
        ]

        return {
            "tarefas_pendentes_por_prioridade": pendentes_por_prioridade,
            "projetos_por_percentual_conclusao": projetos_por_percentual_conclusao,
            "tarefas_concluidas_por_usuario": tarefas_concluidas_por_usuario,
        }
