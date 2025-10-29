"""
Knowledge base routes
"""
from typing import List
from fastapi import APIRouter, Depends, Query, status
from app.api.v1.schemas.knowledge import (
    KnowledgeBaseCreate,
    KnowledgeBaseUpdate,
    KnowledgeBaseResponse,
    KnowledgeBaseSearchRequest
)
from app.api.v1.dependencies import (
    get_knowledge_service,
    KnowledgeBaseService,
    CurrentUser
)

router = APIRouter(prefix="/knowledge", tags=["Knowledge Base"])


@router.post("", response_model=KnowledgeBaseResponse, status_code=status.HTTP_201_CREATED)
async def create_entry(
    data: KnowledgeBaseCreate,
    current_user: CurrentUser,
    service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Create new knowledge base entry"""
    return await service.create_entry(data.question, data.answer, data.source)


@router.get("", response_model=List[KnowledgeBaseResponse])
async def get_all_entries(
    current_user: CurrentUser,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Get all knowledge base entries"""
    return await service.get_all(skip=skip, limit=limit)


@router.get("/{entry_id}", response_model=KnowledgeBaseResponse)
async def get_entry(
    entry_id: int,
    current_user: CurrentUser,
    service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Get knowledge base entry by ID"""
    return await service.get_entry(entry_id)


@router.post("/search", response_model=List[KnowledgeBaseResponse])
async def search_entries(
    search: KnowledgeBaseSearchRequest,
    current_user: CurrentUser,
    service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Search knowledge base entries"""
    return await service.search(search.query, search.limit)


@router.put("/{entry_id}", response_model=KnowledgeBaseResponse)
async def update_entry(
    entry_id: int,
    data: KnowledgeBaseUpdate,
    current_user: CurrentUser,
    service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Update knowledge base entry"""
    return await service.update_entry(entry_id, data.question, data.answer)


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_entry(
    entry_id: int,
    current_user: CurrentUser,
    service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Delete knowledge base entry"""
    await service.delete_entry(entry_id)
    return None
