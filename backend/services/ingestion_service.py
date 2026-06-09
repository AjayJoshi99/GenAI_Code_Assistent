from collections import defaultdict
import uuid

from utils.code_chunker import chunk_repository
from vectore_store.vector_store import store_chunks
from utils.ast_parser import generate_ast_graph
from utils.neo4j_manager import Neo4jManager
from services.repository_summary_service import RepositorySummaryService
from repository.summary_repo import SummaryRepo


class IngestionService:

    def __init__(self, summary_repo: SummaryRepo, repository_summary_service: RepositorySummaryService, neo4j_manager: Neo4jManager):
        self.repository_summary_service = repository_summary_service
        self.neo4j_manager = neo4j_manager
        self.summary_repo = summary_repo

    def ingest_repo(self, db, repo_path: str, user_id: str):
        repo_id = str(uuid.uuid4())

        chunks = chunk_repository(repo_path)
        print(f"Generated {len(chunks)} chunks from the repository.")

        store_chunks(chunks, repo_id=repo_id, user_id=user_id)

        groped_chunks = self.group_chunks_by_file(chunks)
        summary = self.repository_summary_service.generate_repo_summaries(groped_chunks)

        print("Stored chunks in the vector store.")
        graph_data = generate_ast_graph(repo_path)

        print("Generated AST graph from the repository.")
        self.neo4j_manager.store_graph(graph_data)

        print("Stored AST graph in Neo4j database.")

        self.summary_repo.save_summary(db, repo_id, user_id, repo_path, summary)

        return repo_id
    
    from collections import defaultdict


    def group_chunks_by_file(self, chunks):

        grouped = defaultdict(list)

        for chunk in chunks:
            grouped[chunk.metadata["file_path"]].append(chunk)

        return grouped
