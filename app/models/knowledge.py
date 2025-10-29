from sqlalchemy import Column, String, Text
from app.models.base import Base, TimestampMixin


class KnowledgeBaseEntry(Base, TimestampMixin):
    __tablename__ = "knowledge_base"
    
    question = Column(String(500), nullable=False, index=True)
    answer = Column(Text, nullable=False)
    source = Column(String(20), default="manual", nullable=False)
    
    def __repr__(self) -> str:
        return f"<KnowledgeBaseEntry {self.id}: {self.question[:50]}...>"
