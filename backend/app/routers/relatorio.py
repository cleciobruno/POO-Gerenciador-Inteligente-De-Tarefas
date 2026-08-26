from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.relatorio import RelatorioResponse
from app.services.relatorio_service import RelatorioService

router = APIRouter(prefix="/relatorios", tags=["relatorios"])


@router.get("", response_model=RelatorioResponse)
def gerar_relatorio(db: Session = Depends(get_db)):
    return RelatorioService(db).gerar()
