import enum

from sqlalchemy import Column, Date, Enum as SAEnum, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Prioridade(str, enum.Enum):
    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"
    URGENTE = "urgente"


class StatusTarefa(str, enum.Enum):
    PENDENTE = "pendente"
    EM_ANDAMENTO = "em_andamento"
    CONCLUIDA = "concluida"


class Tarefa(Base):
    __tablename__ = "tarefa"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String, nullable=True)
    prioridade = Column(SAEnum(Prioridade), nullable=False, default=Prioridade.MEDIA)
    data_limite = Column(Date, nullable=False)
    status = Column(SAEnum(StatusTarefa), nullable=False, default=StatusTarefa.PENDENTE)
    projeto_id = Column(Integer, ForeignKey("projeto.id"), nullable=False)

    projeto = relationship("Projeto", back_populates="tarefas")
