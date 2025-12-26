from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models import RecommendRequest, RepoAnalyzeRequest
from .recommend import recommend_tech_stack
from .analyzer import analyze_repo
from .dataset import get_category_options

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "Backend running"}

@app.post("/recommend")
def recommend(req: RecommendRequest):
    return recommend_tech_stack(req.category, req.scale, req.budget)

@app.post("/analyze-repo")
def analyze(req: RepoAnalyzeRequest):
    return analyze_repo(req.repo_url)


@app.get("/categories")
def categories():
    """Return available categories with budgets and scales.
    Useful for frontends to populate selectors.
    """
    return get_category_options()
