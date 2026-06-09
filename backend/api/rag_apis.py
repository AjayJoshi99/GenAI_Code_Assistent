from fastapi import APIRouter, UploadFile, Depends
from sqlalchemy.orm import Session
from typing import Annotated

from database.db_connectin import get_db_connection
from services.summary_service import SummaryService
from services.rag_api_services import RAGServices
from repository.summary_repo import SummaryRepo


router = APIRouter()
rag_services = RAGServices()


@router.post("/upload")
async def rag_endpoint(file: UploadFile, db_session : Annotated[Session, Depends(get_db_connection)]):
    result = await rag_services.process_file(db_session, file)
    return result


@router.get("/summary")
async def get_summary( db_session : Annotated[Session, Depends(get_db_connection)], repo_id: str, user_id: str):

    service = SummaryService(SummaryRepo())

    return {
        "summary":
        service.get_summary(
            db_session,
            repo_id
        )
    }
