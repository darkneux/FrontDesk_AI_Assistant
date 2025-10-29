"""
Dependency injection for FastAPI routes
"""
from typing import Annotated
from fastapi import Depends, Request, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from jose import JWTError

from app.core.database import get_db_session
from app.core.cache import get_cache_service, CacheService
from app.core.security import decode_token
from app.core.exceptions import AuthenticationError, AuthorizationError
from app.repositories.user_repository import UserRepository
from app.repositories.knowledge_repository import KnowledgeBaseRepository
from app.repositories.request_repository import RequestRepository
from app.services.auth_service import AuthService
from app.services.knowledge_service import KnowledgeBaseService
from app.services.request_service import RequestService
from app.services.user_service import UserService
from app.services.analytics_service import AnalyticsService
from app.models.user import UserRole
from typing import Optional


# Database session dependency
DatabaseDep = Annotated[AsyncSession, Depends(get_db_session)]

# Cache service dependency
async def get_cache_dep() -> CacheService:
    return await get_cache_service()

CacheDep = Annotated[CacheService, Depends(get_cache_dep)]


# Repository dependencies
async def get_user_repository(db: DatabaseDep) -> UserRepository:
    return UserRepository(db)


async def get_knowledge_repository(db: DatabaseDep) -> KnowledgeBaseRepository:
    return KnowledgeBaseRepository(db)


async def get_request_repository(db: DatabaseDep) -> RequestRepository:
    return RequestRepository(db)


# Service dependencies
async def get_auth_service(
    user_repo: Annotated[UserRepository, Depends(get_user_repository)],
    cache: CacheDep
) -> AuthService:
    return AuthService(user_repo, cache)


async def get_knowledge_service(
    knowledge_repo: Annotated[KnowledgeBaseRepository, Depends(get_knowledge_repository)],
    cache: CacheDep
) -> KnowledgeBaseService:
    return KnowledgeBaseService(knowledge_repo, cache)


async def get_request_service(
    request_repo: Annotated[RequestRepository, Depends(get_request_repository)]
) -> RequestService:
    return RequestService(request_repo)


async def get_user_service(
    user_repo: Annotated[UserRepository, Depends(get_user_repository)],
    db: DatabaseDep
) -> UserService:
    return UserService(user_repo, db)


async def get_analytics_service(db: DatabaseDep) -> AnalyticsService:
    return AnalyticsService(db)


# Authentication dependency
async def get_current_user(
    request: Request,
    db: DatabaseDep
) -> dict:
    """Get current authenticated user from token"""
    token = getattr(request.state, "token", None)
    
    if not token:
        raise AuthenticationError("Authentication required")
    
    try:
        payload = decode_token(token)
        user_id: str = payload.get("sub")
        username: str = payload.get("username")
        role: str = payload.get("role")
        
        if user_id is None:
            raise AuthenticationError("Invalid token")
        
        user_repo = UserRepository(db)
        user = await user_repo.get_by_id(int(user_id))
        
        if user is None:
            raise AuthenticationError("User not found")
        
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role.value,
            "status": user.status.value
        }
    except JWTError:
        raise AuthenticationError("Invalid token")


def require_role(required_role: UserRole):
    """Dependency factory for role-based authorization"""
    async def role_checker(current_user: dict = Depends(get_current_user)) -> dict:
        if current_user["role"] != required_role.value:
            raise AuthorizationError(f"Requires {required_role.value} role")
        return current_user
    return role_checker

# Type aliases for cleaner route signatures
CurrentUser = Annotated[dict, Depends(get_current_user)]
AdminUser = Annotated[dict, Depends(require_role(UserRole.ADMIN))]
