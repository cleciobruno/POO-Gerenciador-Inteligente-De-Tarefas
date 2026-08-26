from sqlalchemy.orm import Session

from app.models.projeto import Projeto
from app.repositories.projeto_repository import ProjetoRepository
from app.schemas.projeto import ProjetoCreate


class ProjetoService:
    """Regras de negocio da entidade Projeto."""

    def __init__(self, db: Session):
        self.repository = ProjetoRepository(db)

    def listar_por_usuario(self, usuario_id: int) -> list[Projeto]:
        return self.repository.listar_por_usuario(usuario_id)

    def buscar_por_id(self, projeto_id: int) -> Projeto | None:
        return self.repository.buscar_por_id(projeto_id)

    def criar(self, dados: ProjetoCreate) -> Projeto:
        projeto = Projeto(nome=dados.nome, usuario_id=dados.usuario_id)
        return self.repository.criar(projeto)

    def remover(self, projeto: Projeto) -> None:
        self.repository.remover(projeto)
