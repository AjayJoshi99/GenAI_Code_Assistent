from sql_models.summary_table import Readme


class ReadmeRepo:

    def create_readme(self, db, repo_id, user_id, repo_name, markdown_content):

        readme = Readme(
            repo_id=repo_id,
            user_id=user_id,
            repo_name=repo_name,
            markdown_content=markdown_content,
        )

        db.add(readme)
        db.commit()

        return readme

    def get_readme(self, db, repo_id):

        return db.query(Readme).filter(Readme.repo_id == repo_id).first()

    def update_readme(self, db, repo_id, markdown_content):

        readme = db.query(Readme).filter(Readme.repo_id == repo_id).first()

        if readme:

            readme.markdown_content = markdown_content

            db.commit()

        return readme
