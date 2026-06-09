class SummaryService:

    def __init__(self, summary_repo):
        self.summary_repo = summary_repo

    def get_summary(self, db_session, repo_id):

        return self.summary_repo.get_by_repo_id(db_session, repo_id)
