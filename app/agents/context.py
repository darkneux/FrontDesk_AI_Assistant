from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from app.services.request_service import RequestService
from app.services.knowledge_service import KnowledgeBaseService


@dataclass
class AgentContext:
    customer_id: str
    session_id: str
    room_name: str
    start_time: datetime
    
    request_service: Optional[RequestService] = None
    knowledge_service: Optional[KnowledgeBaseService] = None
    
    def __post_init__(self):
        if self.start_time is None:
            self.start_time = datetime.utcnow()
