from fastapi import APIRouter, UploadFile

from services.summary_service import SummaryService
from services.rag_api_services import RAGServices

router = APIRouter()
rag_services = RAGServices()


@router.post("/upload")
async def rag_endpoint(file: UploadFile):
    result = await rag_services.process_file(file)
    return result


@router.get("/summary")
async def get_summary():

    service = SummaryService()

    return {"summary": service.generate_summary()}
