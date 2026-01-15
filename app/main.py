from fastapi import FastAPI
from app.schemas import MatchRequest, MatchResponse
from app.matcher import simple_match_score

app = FastAPI(title="AI Resume Job Matcher")

@app.get("/health")
def health():
    return {"status": "running"}

@app.post("/match", response_model=MatchResponse)
def match(req: MatchRequest):
    score = simple_match_score(req.resume_text, req.job_description)
    return {"match_score": score}
