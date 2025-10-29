"""
Help request schemas
"""
from pydantic import BaseModel, Field
from typing import Optional


class HelpRequestCreate(BaseModel):
    """Create help request"""
    customer_identifier: str = Field(..., min_length=1)
    question_text: str = Field(..., min_length=5)
    details: Optional[str] = None


class HelpRequestResolve(BaseModel):
    """Resolve help request"""
    answer: str = Field(..., min_length=10)


class HelpRequestResponse(BaseModel):
    """Help request response"""
    id: int
    customer_identifier: str
    question_text: str
    details: Optional[str]
    status: str
    supervisor_answer: Optional[str]
    created_at: str
    resolved_at: Optional[str]
    resolved_by: Optional[int]
    resolver_name: Optional[str]
    
    class Config:
        from_attributes = True
