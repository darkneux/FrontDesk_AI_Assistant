from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from sqlalchemy.orm import selectinload

from app.repositories.base import BaseRepository
from app.models.request import HelpRequest, RequestStatus


class RequestRepository(BaseRepository[HelpRequest]):
    def __init__(self, session: AsyncSession):
        super().__init__(HelpRequest, session)
    
    async def get_pending_by_customer(
        self,
        customer_id: str,
        question: str
    ) -> Optional[HelpRequest]:
        result = await self.session.execute(
            select(HelpRequest).where(
                HelpRequest.customer_identifier == customer_id,
                HelpRequest.question_text == question,
                HelpRequest.status == RequestStatus.PENDING
            )
        )
        return result.scalar_one_or_none()
    
    async def get_by_status(
        self,
        status: RequestStatus,
        skip: int = 0,
        limit: int = 100
    ) -> List[HelpRequest]:
        result = await self.session.execute(
            select(HelpRequest)
            .where(HelpRequest.status == status)
            .order_by(desc(HelpRequest.created_at))
            .offset(skip)
            .limit(limit)
            .options(selectinload(HelpRequest.resolver))
        )
        return list(result.scalars().all())
    
    async def get_by_customer(
        self,
        customer_id: str,
        limit: int = 50
    ) -> List[HelpRequest]:
        result = await self.session.execute(
            select(HelpRequest)
            .where(HelpRequest.customer_identifier == customer_id)
            .order_by(desc(HelpRequest.created_at))
            .limit(limit)
            .options(selectinload(HelpRequest.resolver))
        )
        return list(result.scalars().all())
    
    async def get_unresolved_for_customer(
        self,
        customer_id: str
    ) -> List[HelpRequest]:
        result = await self.session.execute(
            select(HelpRequest).where(
                HelpRequest.customer_identifier == customer_id,
                HelpRequest.status == RequestStatus.RESOLVED,
                HelpRequest.supervisor_answer.isnot(None)
            ).order_by(desc(HelpRequest.resolved_at))
        )
        return list(result.scalars().all())
