from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.tarefa import StatusTarefa


class Projeto(Base):
    __tablename__ = "projeto"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nome = Column(String, nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), nullable=False)

    usuario = relationship("Usuario", back_populates="projetos")
    tarefas = relationship("Tarefa", back_populates="projeto", cascade="all, delete-orphan")

    @property
    def total_tarefas(self) -> int:
        return len(self.tarefas)

    @property
    def tarefas_concluidas(self) -> int:
        return sum(1 for tarefa in self.tarefas if tarefa.status == StatusTarefa.CONCLUIDA)

    @property
    def percentual_conclusao(self) -> float:
        if not self.total_tarefas:
            return 0.0
        return round(self.tarefas_concluidas / self.total_tarefas * 100, 2)
