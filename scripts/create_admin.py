import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.database import AsyncSessionLocal, init_db
from app.core.security import hash_password
from app.models.user import User, UserRole, UserStatus
from sqlalchemy import select
from app.core.logging import setup_logging, get_logger

setup_logging()
logger = get_logger(__name__)


async def create_admin_user():
    async with AsyncSessionLocal() as session:
        try:
            email = "admin@gmail.com"
            password = "admin@pass"
            username = "admin"
            full_name = "admin"
            
            existing = await session.execute(
                select(User).where(User.email == email)
            )
            if existing.scalar_one_or_none():
                logger.info(f"User with email {email} already exists")
                print(f"? User with email {email} already exists!")
                return
            
            existing_username = await session.execute(
                select(User).where(User.username == username)
            )
            if existing_username.scalar_one_or_none():
                logger.info(f"Username {username} already exists")
                print(f"? Username {username} already exists!")
                return
            
            admin_user = User(
                username=username,
                email=email,
                password_hash=hash_password(password),
                full_name=full_name,
                role=UserRole.ADMIN,
                status=UserStatus.APPROVED
            )
            
            session.add(admin_user)
            await session.commit()
            await session.refresh(admin_user)
            
            logger.info(f"Admin user created: {email}")
            print(f"? Admin user created successfully!")
            print(f"   Email: {email}")
            print(f"   Username: {username}")
            print(f"   Password: {password}")
            print(f"   Role: ADMIN")
            print(f"   Status: APPROVED")
            
        except Exception as e:
            await session.rollback()
            logger.error(f"Error creating admin user: {e}", exc_info=True)
            print(f"? Error creating admin user: {e}")
            raise


async def main():
    await init_db()
    await create_admin_user()


if __name__ == "__main__":
    asyncio.run(main())
