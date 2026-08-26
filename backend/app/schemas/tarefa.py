from datetime import date

from pydantic import BaseModel, ConfigDict

from app.models.tarefa import Prioridade, StatusTarefa


class TarefaCreate(BaseModel):
    titulo: str
    descricao: str | None = None
    prioridade: Prioridade
    data_limite: date


class TarefaStatusUpdate(BaseModel):
    status: StatusTarefa


class TarefaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descricao: str | None
    prioridade: Prioridade
    data_limite: date
    status: StatusTarefa
    projeto_id: int
