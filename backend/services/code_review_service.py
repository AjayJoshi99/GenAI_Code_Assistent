import re

from vectore_store.vector_store import search_code
from utils.llm import review_code


class CodeReviewService:

    def __init__(self, neo4j_manager, summary_repo):
        self.neo4j = neo4j_manager
        self.summary_repo = summary_repo

    def get_suggestions(self, repo_id, query, db):

        vector_results = search_code(query=query, repo_id=repo_id)

        documents = vector_results["documents"][0]

        code_context = "\n\n".join(documents)

        function_names = self.extract_functions(documents)

        graph_context = self.neo4j.get_function_dependencies(function_names)

        summary = self.summary_repo.get_by_repo_id(db, repo_id)

        llm_response = review_code(
            context=f"Summary: {summary}\nCode Context: {code_context}\nGraph Context: {graph_context}",
            query=query,
        )

        return {"llm_response": llm_response}

    def extract_functions(self, documents):

        pattern = r"def\s+([a-zA-Z_][a-zA-Z0-9_]*)"

        functions = []

        for doc in documents:

            functions.extend(re.findall(pattern, doc))

        return list(set(functions))
