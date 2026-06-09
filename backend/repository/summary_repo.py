from sql_models.summary_table import Repository


class SummaryRepo:

    def save_summary(self, db, repo_id: str, user_id: str, repo_name: str, summary: str):
        print(f"Saving summary for repo_id: {repo_id}, user_id: {user_id}")

        repository = Repository(
            repo_id=repo_id,
            user_id=user_id,
            repo_name=repo_name,
            summary=summary
        )

        db.add(repository)
        db.commit()

    def get_by_repo_id(self, db, repo_id: str):

        repository = db.query(Repository).filter(Repository.repo_id == repo_id).first()

        return repository