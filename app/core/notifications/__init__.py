"""
Notification system using Strategy Pattern
Extensible for multiple notification types (console, SMS, email, push, etc.)
"""
from app.core.notifications.console_notifier import ConsoleNotifier
from app.core.notifications.base import NotificationStrategy, NotificationResult

__all__ = [
    "NotificationStrategy",
    "NotificationResult",
    "ConsoleNotifier",
]
