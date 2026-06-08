from utils.code_chunker import chunk_repository
from vectore_store.vector_store import store_chunks
from utils.ast_parser import generate_ast_graph
from utils.neo4j_manager import Neo4jManager

class IngestionService:

    def __init__(self):

        self.neo4j_manager = Neo4jManager()

    def ingest_repo(self, repo_path: str):

        chunks = chunk_repository(repo_path)
        print(f"Generated {len(chunks)} chunks from the repository.")

        repo_id = store_chunks(chunks)

        print("Stored chunks in the vector store.")
        graph_data = generate_ast_graph(repo_path)

        print("Generated AST graph from the repository.")
        self.neo4j_manager.store_graph(graph_data)

        print("Stored AST graph in Neo4j database.")

        return repo_id