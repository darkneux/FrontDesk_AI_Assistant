"""
Console notification strategy
Logs supervisor responses to console (for development/monitoring)
"""
from app.core.notifications.base import NotificationStrategy, NotificationResult
from app.core.events import SupervisorResponseEvent
from app.core.logging import get_logger

logger = get_logger(__name__)


class ConsoleNotifier(NotificationStrategy):
    """
    Console notification - logs supervisor responses
    
    Strategy Pattern - can be replaced with SMS, email, etc.
    """
    
    @property
    def name(self) -> str:
        return "console"
    
    def send(self, event: SupervisorResponseEvent) -> NotificationResult:
        """
        Log supervisor response to console
        
        Returns NotificationResult for consistency with other strategies
        """
        try:
            logger.info("=" * 70)
            logger.info("📞 SUPERVISOR RESPONSE RECEIVED")
            logger.info("=" * 70)
            logger.info(f"Request ID: #{event.request_id}")
            logger.info(f"Customer: {event.customer_name} ({event.customer_identifier})")
            logger.info(f"Phone: {event.customer_phone}")
            logger.info(f"Question: {event.question}")
            logger.info(f"Answer: {event.supervisor_answer}")
            logger.info(f"Resolved by: {event.resolver_name} (ID: {event.resolved_by})")
            logger.info(f"Resolved at: {event.resolved_at.isoformat()}")
            logger.info("=" * 70)
            logger.info("💬 NOTIFICATION: Customer will be notified via SMS/Email in future")
            logger.info("=" * 70)
            
            return NotificationResult(
                success=True,
                message=f"Logged supervisor response for request #{event.request_id}"
            )
        except Exception as e:
            logger.error(f"Error logging supervisor response: {e}", exc_info=True)
            return NotificationResult(
                success=False,
                message="Failed to log supervisor response",
                error=str(e)
            )
