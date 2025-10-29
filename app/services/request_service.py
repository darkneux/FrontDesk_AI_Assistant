import re
from typing import List, Optional
from datetime import datetime

from app.repositories.request_repository import RequestRepository
from app.core.exceptions import NotFoundError, ValidationError, DuplicateEntryError
from app.models.request import RequestStatus, HelpRequest
from app.core.events import SupervisorResponseEvent, event_dispatcher
from app.core.logging import get_logger

logger = get_logger(__name__)


class RequestService:
    def __init__(self, repository: RequestRepository):
        self.repository = repository
    
    async def create_request(
        self,
        customer_id: str,
        question: str,
        details: Optional[str] = None
    ) -> dict:
        if not customer_id or not customer_id.strip():
            raise ValidationError("Customer ID is required")
        if not question or not question.strip():
            raise ValidationError("Question is required")
        
        existing = await self.repository.get_pending_by_customer(
            customer_id.strip(),
            question.strip()
        )
        if existing:
            raise DuplicateEntryError(
                "A similar request is already pending. Please wait for a response."
            )
        
        request = await self.repository.create(
            customer_identifier=customer_id.strip(),
            question_text=question.strip(),
            details=details.strip() if details else None,
            status=RequestStatus.PENDING
        )
        
        try:
            await self.repository.session.commit()
        except Exception as e:
            await self.repository.session.rollback()
            logger.error(f"Failed to commit help request: {e}")
            raise
        
        return {
            "id": request.id,
            "customer_identifier": request.customer_identifier,
            "question_text": request.question_text,
            "details": request.details,
            "status": request.status.value,
            "created_at": request.created_at.isoformat()
        }
    
    def _parse_customer_info(self, details: Optional[str]) -> tuple[str, str]:
        if not details:
            return "Unknown", "Unknown"
        
        name_match = re.search(r'Customer:\s*([^,]+)', details, re.IGNORECASE)
        phone_match = re.search(r'Phone:\s*([^\s,]+)', details, re.IGNORECASE)
        
        name = name_match.group(1).strip() if name_match else "Unknown"
        phone = phone_match.group(1).strip() if phone_match else "Unknown"
        
        return name, phone
    
    async def resolve_request(
        self,
        request_id: int,
        answer: str,
        resolved_by: int
    ) -> dict:
        if not answer or not answer.strip():
            raise ValidationError("Answer is required")
        
        request = await self.repository.get_by_id(request_id)
        if not request:
            raise NotFoundError("Help request", str(request_id))
        
        updated = await self.repository.update(
            request_id,
            status=RequestStatus.RESOLVED,
            supervisor_answer=answer.strip(),
            resolved_at=datetime.utcnow(),
            resolved_by=resolved_by
        )
        
        await self.repository.session.commit()
        
        from sqlalchemy import select
        from sqlalchemy.orm import selectinload
        result = await self.repository.session.execute(
            select(HelpRequest)
            .where(HelpRequest.id == request_id)
            .options(selectinload(HelpRequest.resolver))
        )
        updated = result.scalar_one()
        
        customer_name, customer_phone = self._parse_customer_info(updated.details)
        
        event = SupervisorResponseEvent(
            request_id=updated.id,
            customer_identifier=updated.customer_identifier,
            customer_phone=customer_phone,
            customer_name=customer_name,
            question=updated.question_text,
            supervisor_answer=updated.supervisor_answer or "",
            resolved_by=resolved_by,
            resolver_name=updated.resolver.full_name if updated.resolver else "Unknown",
            resolved_at=updated.resolved_at or datetime.utcnow()
        )
        
        event_dispatcher.dispatch(event)
        
        logger.info(f"Request #{request_id} resolved and notification dispatched")
        
        return {
            "id": updated.id,
            "customer_identifier": updated.customer_identifier,
            "question_text": updated.question_text,
            "details": updated.details,
            "status": updated.status.value,
            "supervisor_answer": updated.supervisor_answer,
            "created_at": updated.created_at.isoformat(),
            "resolved_at": updated.resolved_at.isoformat() if updated.resolved_at else None,
            "resolved_by": updated.resolved_by,
            "resolver_name": updated.resolver.full_name if updated.resolver else None
        }
    
    async def get_by_status(
        self,
        status: RequestStatus,
        skip: int = 0,
        limit: int = 100
    ) -> List[dict]:
        requests = await self.repository.get_by_status(status, skip=skip, limit=limit)
        
        return [{
            "id": req.id,
            "customer_identifier": req.customer_identifier,
            "question_text": req.question_text,
            "details": req.details,
            "status": req.status.value,
            "supervisor_answer": req.supervisor_answer,
            "created_at": req.created_at.isoformat(),
            "resolved_at": req.resolved_at.isoformat() if req.resolved_at else None,
            "resolved_by": req.resolved_by,
            "resolver_name": req.resolver.full_name if req.resolver else None
        } for req in requests]
    
    async def get_by_customer(self, customer_id: str, limit: int = 50) -> List[dict]:
        requests = await self.repository.get_by_customer(customer_id, limit=limit)
        
        return [{
            "id": req.id,
            "customer_identifier": req.customer_identifier,
            "question_text": req.question_text,
            "status": req.status.value,
            "supervisor_answer": req.supervisor_answer,
            "created_at": req.created_at.isoformat(),
            "resolved_at": req.resolved_at.isoformat() if req.resolved_at else None
        } for req in requests]
    
    async def get_unresolved_for_customer(self, customer_id: str) -> List[dict]:
        requests = await self.repository.get_unresolved_for_customer(customer_id)
        
        return [{
            "id": req.id,
            "question_text": req.question_text,
            "supervisor_answer": req.supervisor_answer,
            "resolved_at": req.resolved_at.isoformat() if req.resolved_at else None
        } for req in requests]
