"""
Knowledge base schemas
"""
from pydantic import BaseModel, Field
from typing import Optional


class KnowledgeBaseCreate(BaseModel):
    """Create knowledge base entry"""
    question: str = Field(..., min_length=5, max_length=500)
    answer: str = Field(..., min_length=10)
    source: str = Field(default="manual", pattern="^(manual|ai)$")


class KnowledgeBaseUpdate(BaseModel):
    """Update knowledge base entry"""
    question: str = Field(..., min_length=5, max_length=500)
    answer: str = Field(..., min_length=10)


class KnowledgeBaseResponse(BaseModel):
    """Knowledge base entry response"""
    id: int
    question: str
    answer: str
    source: str = "manual"
    created_at: str
    updated_at: str
    
    class Config:
        from_attributes = True


class KnowledgeBaseSearchRequest(BaseModel):
    """Search request"""
    query: str = Field(..., min_length=2)
    limit: int = Field(10, ge=1, le=50)
