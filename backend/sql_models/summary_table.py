from sqlalchemy import Column, String, Text

from database.db_connectin import base


class Repository(base):

    __tablename__ = "repositories"

    repo_id = Column(String, primary_key=True)

    user_id = Column(String, nullable=False)

    repo_name = Column(String, nullable=False)

    summary = Column(Text, nullable=True)


class Readme(base):
    __tablename__ = "readmes"

    repo_id = Column(String, primary_key=True)
    user_id = Column(String, nullable=False)

    repo_name = Column(String)

    markdown_content = Column(Text)
