"""
Help request routes
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from app.api.v1.schemas.request import (
    HelpRequestCreate,
    HelpRequestResolve,
    HelpRequestResponse
)
from app.api.v1.dependencies import (
    get_request_service,
    get_knowledge_service,
    RequestService,
    KnowledgeBaseService,
    CurrentUser
)
from app.core.exceptions import DuplicateEntryError
from app.models.request import RequestStatus

router = APIRouter(prefix="/requests", tags=["Help Requests"])


@router.post("", response_model=HelpRequestResponse, status_code=status.HTTP_201_CREATED)
async def create_request(
    data: HelpRequestCreate,
    service: RequestService = Depends(get_request_service)
):
    """Create new help request (used by agent)"""
    return await service.create_request(
        data.customer_identifier,
        data.question_text,
        data.details
    )


@router.get("", response_model=List[HelpRequestResponse])
async def get_requests(
    current_user: CurrentUser,
    status_filter: Optional[RequestStatus] = Query(None, alias="status"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    service: RequestService = Depends(get_request_service)
):
    """Get help requests with optional status filter"""
    if status_filter:
        return await service.get_by_status(status_filter, skip=skip, limit=limit)
    
    # Get all statuses
    all_requests = []
    for req_status in RequestStatus:
        requests = await service.get_by_status(req_status, skip=skip, limit=limit)
        all_requests.extend(requests)
    
    return all_requests[:limit]


@router.get("/{request_id}", response_model=HelpRequestResponse)
async def get_request(
    request_id: int,
    current_user: CurrentUser,
    service: RequestService = Depends(get_request_service)
):
    """Get help request by ID"""
    # Implementation would need get_by_id in service
    # For now, returning from status query
    requests = await service.get_by_status(RequestStatus.PENDING)
    request = next((r for r in requests if r["id"] == request_id), None)
    if not request:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("Help request", str(request_id))
    return request


@router.post("/{request_id}/resolve", response_model=HelpRequestResponse)
async def resolve_request(
    request_id: int,
    data: HelpRequestResolve,
    current_user: CurrentUser,
    service: RequestService = Depends(get_request_service),
    knowledge_service: KnowledgeBaseService = Depends(get_knowledge_service)
):
    """Resolve a help request and auto-learn from the answer"""
    resolved = await service.resolve_request(
        request_id,
        data.answer,
        current_user["id"]
    )
    
    # Auto-learn: Add question-answer pair to knowledge base
    question = resolved["question_text"]
    answer = resolved["supervisor_answer"]
    
    if question and answer and len(question.strip()) > 5 and len(answer.strip()) > 5:
        try:
            from app.core.logging import get_logger
            logger = get_logger(__name__)
            
            question_normalized = question.strip()
            
            # Try to find exact match in KB
            search_results = await knowledge_service.search(question_normalized, limit=10)
            
            existing = None
            for result in search_results:
                if result["question"].strip().lower() == question_normalized.lower():
                    existing = result
                    break
            
            if existing:
                # Update existing entry with the new answer
                try:
                    await knowledge_service.update_entry(
                        existing["id"],
                        question=question_normalized,
                        answer=answer.strip()
                    )
                    logger.info(f"? Updated KB entry #{existing['id']} with new answer from supervisor")
                except Exception as update_err:
                    logger.warning(f"Failed to update KB entry: {update_err}")
            else:
                # Create new entry with source="ai" (learned from supervisor)
                try:
                    await knowledge_service.create_entry(
                        question=question_normalized,
                        answer=answer.strip(),
                        source="ai"
                    )
                    logger.info(f"? Auto-learned new KB entry: {question_normalized[:50]}...")
                except DuplicateEntryError:
                    logger.info(f"KB entry already exists for: {question_normalized[:50]}...")
                except Exception as create_err:
                    logger.warning(f"Failed to create KB entry: {create_err}")
            
        except Exception as e:
            from app.core.logging import get_logger
            logger = get_logger(__name__)
            logger.warning(f"Failed to auto-learn from resolved request: {e}", exc_info=True)
    
    return resolved


@router.get("/customer/{customer_id}", response_model=List[HelpRequestResponse])
async def get_customer_requests(
    customer_id: str,
    current_user: CurrentUser,
    limit: int = Query(50, ge=1, le=100),
    service: RequestService = Depends(get_request_service)
):
    """Get all requests for a customer"""
    return await service.get_by_customer(customer_id, limit=limit)


@router.get("/customer/{customer_id}/unresolved", response_model=List[HelpRequestResponse])
async def get_unresolved_for_customer(
    customer_id: str,
    service: RequestService = Depends(get_request_service)
):
    """Get unresolved requests for customer (used by agent)"""
    return await service.get_unresolved_for_customer(customer_id)
