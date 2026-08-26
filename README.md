# POO - Gerenciador Inteligente de Tarefas

Base full-stack simples: backend Python (FastAPI + SQLAlchemy), frontend Vue 3 (Vite) e banco SQLite.

## Estrutura

```
backend/
  app/
    models/       # entidades (SQLAlchemy)
    schemas/      # validacao de entrada/saida (Pydantic)
    repositories/ # acesso a dados
    services/     # regras de negocio
    routers/      # endpoints HTTP
frontend/
  src/
    components/   # UsuarioForm, UsuarioList
    services/     # UsuarioService (chamadas HTTP)
docker-compose.yml
```

## Como rodar

```bash
docker compose up --build
```

- Backend: http://localhost:8000 (docs interativos em http://localhost:8000/docs)
- Frontend: http://localhost:5173

O banco SQLite fica persistido no volume Docker `db_data`.

## Rodando sem Docker (opcional)

Backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```
