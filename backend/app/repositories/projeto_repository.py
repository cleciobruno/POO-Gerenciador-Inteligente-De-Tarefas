from sqlalchemy.orm import Session

from app.models.projeto import Projeto


class ProjetoRepository:
    """Encapsula o acesso a dados da entidade Projeto."""

    def __init__(self, db: Session):
        self.db = db

    def listar_por_usuario(self, usuario_id: int) -> list[Projeto]:
        return self.db.query(Projeto).filter(Projeto.usuario_id == usuario_id).all()

    def buscar_por_id(self, projeto_id: int) -> Projeto | None:
        return self.db.query(Projeto).filter(Projeto.id == projeto_id).first()

    def criar(self, projeto: Projeto) -> Projeto:
        self.db.add(projeto)
        self.db.commit()
        self.db.refresh(projeto)
        return projeto

    def remover(self, projeto: Projeto) -> None:
        self.db.delete(projeto)
        self.db.commit()
