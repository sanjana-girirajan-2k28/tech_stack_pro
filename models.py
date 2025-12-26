from pydantic import BaseModel

class RecommendRequest(BaseModel):
    category: str
    scale: str
    budget: str

class RepoAnalyzeRequest(BaseModel):
    repo_url: str
