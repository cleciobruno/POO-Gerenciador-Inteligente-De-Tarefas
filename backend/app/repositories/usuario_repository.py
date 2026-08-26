from sqlalchemy.orm import Session

from app.models.usuario import Usuario


class UsuarioRepository:
    """Encapsula o acesso a dados da entidade Usuario."""

    def __init__(self, db: Session):
        self.db = db

    def listar(self) -> list[Usuario]:
        return self.db.query(Usuario).all()

    def buscar_por_id(self, usuario_id: int) -> Usuario | None:
        return self.db.query(Usuario).filter(Usuario.id == usuario_id).first()

    def buscar_por_email(self, email: str) -> Usuario | None:
        return self.db.query(Usuario).filter(Usuario.email == email).first()

    def criar(self, usuario: Usuario) -> Usuario:
        self.db.add(usuario)
        self.db.commit()
        self.db.refresh(usuario)
        return usuario
