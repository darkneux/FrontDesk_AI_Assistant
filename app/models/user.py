from sqlalchemy import Column, String, Enum, Text
from sqlalchemy.orm import relationship
import enum
from app.models.base import Base, TimestampMixin


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    SUPERVISOR = "supervisor"


class UserStatus(str, enum.Enum):
    APPROVED = "approved"
    PENDING = "pending"
    REJECTED = "rejected"


class User(Base, TimestampMixin):
    __tablename__ = "supervisors"
    
    username = Column(String(80), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(120), unique=True, nullable=False, index=True)
    full_name = Column(String(200), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.SUPERVISOR, nullable=False)
    status = Column(Enum(UserStatus), default=UserStatus.PENDING, nullable=False)
    bio = Column(Text, nullable=True)
    profile_pic = Column(Text, nullable=True)
    
    help_requests = relationship(
        "HelpRequest",
        foreign_keys="HelpRequest.resolved_by",
        back_populates="resolver"
    )
    
    def __repr__(self) -> str:
        return f"<User {self.username} ({self.role.value})>"
