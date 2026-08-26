from pydantic import BaseModel, ConfigDict


class ProjetoCreate(BaseModel):
    nome: str
    usuario_id: int


class ProjetoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    usuario_id: int
    total_tarefas: int
    tarefas_concluidas: int
    percentual_conclusao: float
