import bcrypt
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas.usuario import UsuarioCreate, UsuarioLogin


class EmailJaCadastradoError(Exception):
    pass


class CredenciaisInvalidasError(Exception):
    pass


class UsuarioService:
    """Regras de negocio da entidade Usuario."""

    def __init__(self, db: Session):
        self.repository = UsuarioRepository(db)

    def listar(self) -> list[Usuario]:
        return self.repository.listar()

    def buscar_por_id(self, usuario_id: int) -> Usuario | None:
        return self.repository.buscar_por_id(usuario_id)

    def cadastrar(self, dados: UsuarioCreate) -> Usuario:
        if self.repository.buscar_por_email(dados.email):
            raise EmailJaCadastradoError(f"Email {dados.email} ja cadastrado")

        usuario = Usuario(
            nome=dados.nome,
            email=dados.email,
            senha=bcrypt.hashpw(dados.senha.encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
        )
        return self.repository.criar(usuario)

    def autenticar(self, dados: UsuarioLogin) -> Usuario:
        usuario = self.repository.buscar_por_email(dados.email)
        senha_confere = usuario and bcrypt.checkpw(
            dados.senha.encode("utf-8"), usuario.senha.encode("utf-8")
        )
        if not senha_confere:
            raise CredenciaisInvalidasError("Email ou senha invalidos")
        return usuario
