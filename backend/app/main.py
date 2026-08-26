from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import projeto, relatorio, tarefa, usuario

Base.metadata.create_all(bind=engine)

app = FastAPI(title="POO Atividade - Gestao de Projetos e Tarefas")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuario.router)
app.include_router(projeto.router)
app.include_router(tarefa.router)
app.include_router(relatorio.router)


@app.get("/")
def raiz():
    return {"status": "ok"}
