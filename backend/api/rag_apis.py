from fastapi import APIRouter, UploadFile, Depends
from sqlalchemy.orm import Session
from typing import Annotated

from database.db_connectin import get_db_connection
from services.summary_service import SummaryService
from services.rag_api_services import RAGServices
from repository.summary_repo import SummaryRepo
from pydantic_schemas.rag_api_schemas import CodeReviewRequest, GenerateReadmeRequest
from services.code_review_service import CodeReviewService
from utils.neo4j_manager import Neo4jManager
from services.readme_service import ReadmeService
from repository.readme_repo import ReadmeRepo


router = APIRouter()
rag_services = RAGServices()


@router.post("/upload")
async def rag_endpoint(
    file: UploadFile, db_session: Annotated[Session, Depends(get_db_connection)]
):
    result = await rag_services.process_file(db_session, file)
    return result


@router.get("/summary")
async def get_summary(
    db_session: Annotated[Session, Depends(get_db_connection)],
    repo_id: str,
    user_id: str,
):

    service = SummaryService(SummaryRepo())

    repository = service.get_summary(db_session, repo_id)

    summary_text = ""
    if repository is not None and hasattr(repository, "summary"):
        summary_text = repository.summary or ""

    return {"repo_id": repo_id, "summary": summary_text, "markdown": summary_text}


@router.post("/review")
async def review_code_endpoint(
    payload: CodeReviewRequest,
    db_session: Annotated[Session, Depends(get_db_connection)],
):

    review_service = CodeReviewService(
        neo4j_manager=Neo4jManager(), summary_repo=SummaryRepo()
    )

    result = review_service.get_suggestions(
        repo_id=payload.repo_id, query=payload.query, db=db_session
    )

    return {"suggestions": result}


@router.post("/generate")
async def generate_readme(
    payload: GenerateReadmeRequest,
    db_session: Annotated[Session, Depends(get_db_connection)],
):

    markdown_content = ReadmeService(SummaryRepo(), Neo4jManager(), ReadmeRepo()).generate_readme(
        db_session=db_session, repo_id=payload.repo_id
    )

    return {"repo_id": payload.repo_id, "markdown": markdown_content}
