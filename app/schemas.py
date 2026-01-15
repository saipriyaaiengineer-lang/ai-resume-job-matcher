from pydantic import BaseModel, Field

class MatchRequest(BaseModel):
    resume_text: str = Field(..., min_length=30)
    job_description: str = Field(..., min_length=30)

class MatchResponse(BaseModel):
    match_score: int
