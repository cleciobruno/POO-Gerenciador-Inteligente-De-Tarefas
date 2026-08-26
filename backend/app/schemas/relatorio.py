from pydantic import BaseModel


class ProjetoRankingItem(BaseModel):
    projeto_id: int
    nome: str
    total_tarefas: int
    tarefas_concluidas: int
    percentual_conclusao: float


class UsuarioConclusaoItem(BaseModel):
    usuario_id: int
    nome: str
    total_concluidas: int


class RelatorioResponse(BaseModel):
    tarefas_pendentes_por_prioridade: dict[str, int]
    projetos_por_percentual_conclusao: list[ProjetoRankingItem]
    tarefas_concluidas_por_usuario: list[UsuarioConclusaoItem]
