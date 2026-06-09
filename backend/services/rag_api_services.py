import zipfile
import tempfile
import shutil
from services.repository_summary_service import RepositorySummaryService
from services.ingestion_service import IngestionService
from services.summary_service import SummaryService
from repository.summary_repo import SummaryRepo 
from utils.neo4j_manager import Neo4jManager


class RAGServices:
    def __init__(self):
        self.ingestion_service = IngestionService(SummaryRepo(), RepositorySummaryService(), Neo4jManager())

    async def process_file(self, db_session, file):
        temp_dir = tempfile.mkdtemp()
        try:
            zip_path = f"{temp_dir}/repo.zip"
            
            with open(zip_path, "wb") as f:
                f.write(await file.read())

            with zipfile.ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(temp_dir)

            print(f"Extracted files to: {temp_dir}")
            repo_id = self.ingestion_service.ingest_repo(db_session, temp_dir, user_id="test_user")

            return {"path": temp_dir, "repo_id": repo_id}

        finally:
            shutil.rmtree(temp_dir) 
            pass