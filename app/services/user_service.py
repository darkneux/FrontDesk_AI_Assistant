from typing import List, Optional
from datetime import datetime, date

from app.repositories.user_repository import UserRepository
from app.core.security import hash_password
from app.core.exceptions import ValidationError, DuplicateEntryError, NotFoundError
from app.models.user import UserRole, UserStatus
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession


class UserService:
    def __init__(self, user_repository: UserRepository, session: AsyncSession):
        self.user_repository = user_repository
        self.session = session
    
    async def register_user(
        self,
        username: str,
        email: str,
        password: str,
        full_name: str
    ) -> dict:
        if not username or not username.strip():
            raise ValidationError("Username is required")
        if not email or not email.strip():
            raise ValidationError("Email is required")
        if not password or len(password) < 8:
            raise ValidationError("Password must be at least 8 characters")
        if not full_name or not full_name.strip():
            raise ValidationError("Full name is required")
        
        existing_user = await self.user_repository.get_by_username(username.strip())
        if existing_user:
            raise DuplicateEntryError("Username already exists")
        
        existing_email = await self.user_repository.get_by_email(email.strip())
        if existing_email:
            raise DuplicateEntryError("Email already exists")
        
        user = await self.user_repository.create(
            username=username.strip(),
            email=email.strip().lower(),
            password_hash=hash_password(password),
            full_name=full_name.strip(),
            role=UserRole.SUPERVISOR,
            status=UserStatus.PENDING
        )
        
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "status": user.status.value,
            "created_at": user.created_at.isoformat()
        }
    
    async def approve_user(self, user_id: int, approved: bool = True) -> dict:
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            raise NotFoundError("User", str(user_id))
        
        if user.status != UserStatus.PENDING:
            raise ValidationError(f"User is already {user.status.value}")
        
        new_status = UserStatus.APPROVED if approved else UserStatus.REJECTED
        updated = await self.user_repository.update(
            user_id,
            status=new_status
        )
        
        return {
            "id": updated.id,
            "username": updated.username,
            "status": updated.status.value
        }
    
    async def get_all_users(self, role: Optional[UserRole] = None, skip: int = 0, limit: int = 100) -> List[dict]:
        if role:
            users = await self.user_repository.get_by_role(role, skip=skip, limit=limit)
        else:
            users = await self.user_repository.get_all(skip=skip, limit=limit)
        
        user_dicts = []
        for user in users:
            stats = await self._get_user_stats(user.id)
            
            user_dicts.append({
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "full_name": user.full_name,
                "role": user.role.value,
                "status": user.status.value,
                "created_at": user.created_at.isoformat(),
                "active_tickets": stats["active_tickets"],
                "resolved_today": stats["resolved_today"]
            })
        
        return user_dicts
    
    async def get_pending_users(self) -> List[dict]:
        users = await self.user_repository.get_pending_registrations()
        
        return [{
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role.value,
            "status": user.status.value,
            "created_at": user.created_at.isoformat()
        } for user in users]
    
    async def _get_user_stats(self, user_id: int) -> dict:
        from app.models.request import HelpRequest, RequestStatus
        
        pending_result = await self.session.execute(
            select(func.count(HelpRequest.id))
            .where(HelpRequest.status == RequestStatus.PENDING)
        )
        active_tickets = pending_result.scalar() or 0
        
        today_start = datetime.combine(date.today(), datetime.min.time())
        resolved_today_result = await self.session.execute(
            select(func.count(HelpRequest.id))
            .where(
                HelpRequest.resolved_by == user_id,
                HelpRequest.status == RequestStatus.RESOLVED,
                HelpRequest.resolved_at >= today_start
            )
        )
        resolved_today = resolved_today_result.scalar() or 0
        
        return {
            "active_tickets": active_tickets,
            "resolved_today": resolved_today
        }
