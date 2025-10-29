from typing import Tuple
from datetime import timedelta

from app.repositories.user_repository import UserRepository
from app.core.security import verify_password, create_access_token, create_refresh_token
from app.core.exceptions import AuthenticationError, ValidationError
from app.core.cache import CacheService
from app.core.config import get_settings
from app.models.user import UserStatus

settings = get_settings()


class AuthService:
    def __init__(self, user_repository: UserRepository, cache_service: CacheService):
        self.user_repository = user_repository
        self.cache = cache_service
        self.max_login_attempts = 5
        self.lockout_duration = 300
    
    async def authenticate(
        self,
        username: str,
        password: str
    ) -> Tuple[dict, str, str]:
        if not username or not password:
            raise ValidationError("Username and password are required")
        
        cache_key = f"login_attempts:{username}"
        attempts = await self.cache.get(cache_key) or 0
        
        if attempts >= self.max_login_attempts:
            raise AuthenticationError(
                f"Too many login attempts. Please try again in {self.lockout_duration // 60} minutes."
            )
        
        user = await self.user_repository.get_active_by_username(username)
        
        if not user:
            user = await self.user_repository.get_by_email(username)
            if user and user.status != UserStatus.APPROVED:
                user = None
        
        if not user:
            await self._record_failed_attempt(cache_key)
            raise AuthenticationError("Invalid username or password")
        
        if not verify_password(password, user.password_hash):
            await self._record_failed_attempt(cache_key)
            raise AuthenticationError("Invalid username or password")
        
        await self.cache.delete(cache_key)
        
        token_data = {
            "sub": str(user.id),
            "username": user.username,
            "role": user.role.value
        }
        
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)
        
        await self.cache.set(
            f"refresh_token:{user.id}",
            refresh_token,
            ttl=settings.REFRESH_TOKEN_EXPIRE_DAYS * 86400
        )
        
        user_dict = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role.value,
            "status": user.status.value
        }
        
        return user_dict, access_token, refresh_token
    
    async def _record_failed_attempt(self, cache_key: str) -> None:
        current = await self.cache.get(cache_key) or 0
        await self.cache.set(
            cache_key,
            current + 1,
            ttl=self.lockout_duration
        )
    
    async def register(self, username: str, email: str, password: str, full_name: str) -> dict:
        from app.services.user_service import UserService
        from app.api.v1.dependencies import get_db_session
        from app.repositories.user_repository import UserRepository
        
        async for db in get_db_session():
            user_repo = UserRepository(db)
            user_service = UserService(user_repo, db)
            return await user_service.register_user(username, email, password, full_name)
