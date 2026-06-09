from pydantic import BaseModel


class CodeReviewRequest(BaseModel):
    repo_id: str
    query: str


class GenerateReadmeRequest(BaseModel):
    repo_id: str