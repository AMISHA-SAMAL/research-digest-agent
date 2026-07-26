from pydantic import BaseModel, HttpUrl, Field
from datetime import datetime
class PaperMetadata(BaseModel):
    title: str
    authors: list[str]
    abstract: str
    published: str
    url: str
    
class RelevanceScore(BaseModel):
    title: str
    relevance_score: int = Field(ge=0, le=10)
    rationale: str = Field(min_length=5)