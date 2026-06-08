import zipfile
import tempfile
import shutil
from services.ingestion_service import IngestionService

class RAGServices:
    def __init__(self):
        self.ingestion_service = IngestionService()

    async def process_file(self, file):
        temp_dir = tempfile.mkdtemp()
        try:
            zip_path = f"{temp_dir}/repo.zip"
            
            with open(zip_path, "wb") as f:
                f.write(await file.read())

            with zipfile.ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(temp_dir)

            print(f"Extracted files to: {temp_dir}")
            repo_id = self.ingestion_service.ingest_repo(temp_dir)

            return {"path": temp_dir, "repo_id": repo_id}

        finally:
            shutil.rmtree(temp_dir) 
            pass