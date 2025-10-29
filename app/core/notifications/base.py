"""
Base notification strategy interface
Strategy Pattern - allows swapping notification methods
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional
from app.core.events import SupervisorResponseEvent


@dataclass
class NotificationResult:
    """Result of a notification attempt"""
    success: bool
    message: str
    error: Optional[str] = None


class NotificationStrategy(ABC):
    """
    Strategy Pattern for notifications
    
    Easy to add new notification types:
    - SMSNotification
    - EmailNotification
    - PushNotification
    - WhatsAppNotification
    etc.
    """
    
    @abstractmethod
    def send(self, event: SupervisorResponseEvent) -> NotificationResult:
        """
        Send notification
        
        Args:
            event: Supervisor response event
            
        Returns:
            NotificationResult with success status
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Notification strategy name"""
        pass
