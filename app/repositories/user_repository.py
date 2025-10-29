from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.repositories.base import BaseRepository
from app.models.user import User, UserRole, UserStatus


class UserRepository(BaseRepository[User]):
    def __init__(self, session: AsyncSession):
        super().__init__(User, session)
    
    async def get_by_username(self, username: str) -> Optional[User]:
        result = await self.session.execute(
            select(User).where(User.username == username)
        )
        return result.scalar_one_or_none()
    
    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.session.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()
    
    async def get_active_by_username(self, username: str) -> Optional[User]:
        result = await self.session.execute(
            select(User).where(
                User.username == username,
                User.status == UserStatus.APPROVED
            )
        )
        return result.scalar_one_or_none()
    
    async def get_by_role(self, role: UserRole, skip: int = 0, limit: int = 100) -> List[User]:
        result = await self.session.execute(
            select(User)
            .where(User.role == role, User.status == UserStatus.APPROVED)
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())
    
    async def get_pending_registrations(self) -> List[User]:
        result = await self.session.execute(
            select(User).where(User.status == UserStatus.PENDING)
        )
        return list(result.scalars().all())
