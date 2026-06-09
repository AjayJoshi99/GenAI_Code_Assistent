from utils.readme_prompt import build_readme_prompt
from vectore_store.vector_store import search_code
from utils.llm import client


class ReadmeService:

    def __init__(self, summary_repository, neo4j_manager, readme_repository):
        self.summary_repository = summary_repository
        self.neo4j_manager = neo4j_manager
        self.readme_repository = readme_repository

    def generate_readme(self, db_session, repo_id: str):

        existing = self.readme_repository.get_readme(
                db_session,
                repo_id
            )

        if existing:
            print("README already exists for this repository. Returning existing README.")
            return existing.markdown_content

        summary = self.summary_repository.get_by_repo_id(db_session, repo_id)

        vector_result = search_code(
            query="project overview architecture api endpoints configuration",
            repo_id=repo_id,
        )

        documents = vector_result["documents"][0]

        code_context = "\n\n".join(documents)

        graph_context = self.neo4j_manager.get_repository_architecture(repo_id)

        prompt = build_readme_prompt(
            summary=summary, code_context=code_context, graph_context=graph_context
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a senior software architect. Generate a README for the given repository"
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        markdown_content = response.choices[0].message.content

        self.readme_repository.create_readme(
            db=db_session,
            repo_id=repo_id,
            user_id="test_user",
            repo_name="generated",
            markdown_content=markdown_content
        )
        return markdown_content
