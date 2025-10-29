from sqlalchemy import Column, String, Text, Enum, DateTime, ForeignKey, Integer
from sqlalchemy.orm import relationship
import enum
from app.models.base import Base, TimestampMixin


class RequestStatus(str, enum.Enum):
    PENDING = "Pending"
    RESOLVED = "Resolved"
    DELIVERED = "Delivered"


class HelpRequest(Base, TimestampMixin):
    __tablename__ = "help_requests"
    
    customer_identifier = Column(String(100), nullable=False, index=True)
    question_text = Column(Text, nullable=False)
    details = Column(Text, nullable=True)
    status = Column(Enum(RequestStatus), default=RequestStatus.PENDING, nullable=False, index=True)
    
    supervisor_answer = Column(Text, nullable=True)
    resolved_at = Column(DateTime(timezone=True), nullable=True)
    resolved_by = Column(Integer, ForeignKey("supervisors.id"), nullable=True)
    
    resolver = relationship(
        "User",
        foreign_keys=[resolved_by],
        back_populates="help_requests"
    )
    
    def __repr__(self) -> str:
        return f"<HelpRequest {self.id}: {self.question_text[:50]}... ({self.status.value})>"
