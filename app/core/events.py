from dataclasses import dataclass
from datetime import datetime
from typing import List, Callable
from app.core.logging import get_logger

logger = get_logger(__name__)


@dataclass
class SupervisorResponseEvent:
    request_id: int
    customer_identifier: str
    customer_phone: str
    customer_name: str
    question: str
    supervisor_answer: str
    resolved_by: int
    resolver_name: str
    resolved_at: datetime


class EventDispatcher:
    def __init__(self):
        self._listeners: List[Callable[[SupervisorResponseEvent], None]] = []
    
    def subscribe(self, handler: Callable[[SupervisorResponseEvent], None]) -> None:
        if handler not in self._listeners:
            self._listeners.append(handler)
            logger.debug(f"Subscribed handler: {handler.__name__}")
    
    def unsubscribe(self, handler: Callable[[SupervisorResponseEvent], None]) -> None:
        if handler in self._listeners:
            self._listeners.remove(handler)
            logger.debug(f"Unsubscribed handler: {handler.__name__}")
    
    def dispatch(self, event: SupervisorResponseEvent) -> None:
        logger.debug(f"Dispatching event: Request #{event.request_id} resolved")
        
        for handler in self._listeners:
            try:
                handler(event)
            except Exception as e:
                logger.error(
                    f"Error in event handler {handler.__name__}: {e}",
                    exc_info=True
                )


event_dispatcher = EventDispatcher()
