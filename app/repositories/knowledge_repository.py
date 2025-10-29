from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.repositories.base import BaseRepository
from app.models.knowledge import KnowledgeBaseEntry


class KnowledgeBaseRepository(BaseRepository[KnowledgeBaseEntry]):
    def __init__(self, session: AsyncSession):
        super().__init__(KnowledgeBaseEntry, session)
    
    async def find_by_question(self, question: str) -> Optional[KnowledgeBaseEntry]:
        result = await self.session.execute(
            select(KnowledgeBaseEntry).where(
                func.lower(KnowledgeBaseEntry.question) == func.lower(question)
            )
        )
        return result.scalar_one_or_none()
    
    async def search(self, query: str, limit: int = 10) -> List[KnowledgeBaseEntry]:
        search_pattern = f"%{query}%"
        result = await self.session.execute(
            select(KnowledgeBaseEntry).where(
                (KnowledgeBaseEntry.question.ilike(search_pattern)) |
                (KnowledgeBaseEntry.answer.ilike(search_pattern))
            ).limit(limit)
        )
        return list(result.scalars().all())
    
    async def get_recent(self, limit: int = 10) -> List[KnowledgeBaseEntry]:
        result = await self.session.execute(
            select(KnowledgeBaseEntry)
            .order_by(KnowledgeBaseEntry.created_at.desc())
            .limit(limit)
        )
        return list(result.scalars().all())
