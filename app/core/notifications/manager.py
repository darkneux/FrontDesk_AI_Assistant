"""
Notification Manager
Factory Pattern - manages multiple notification strategies
"""
from typing import List, Optional
from app.core.notifications.base import NotificationStrategy, NotificationResult
from app.core.events import SupervisorResponseEvent
from app.core.logging import get_logger

logger = get_logger(__name__)


class NotificationManager:
    """
    Notification Manager using Factory Pattern
    
    Manages multiple notification strategies
    Can send notifications via multiple channels simultaneously
    """
    
    def __init__(self, strategies: Optional[List[NotificationStrategy]] = None):
        """
        Initialize with notification strategies
        
        Args:
            strategies: List of notification strategies to use
                       If None, defaults to ConsoleNotifier
        """
        self.strategies: List[NotificationStrategy] = strategies or []
    
    def add_strategy(self, strategy: NotificationStrategy) -> None:
        """Add a notification strategy"""
        if strategy not in self.strategies:
            self.strategies.append(strategy)
            logger.info(f"Added notification strategy: {strategy.name}")
    
    def remove_strategy(self, strategy_name: str) -> None:
        """Remove a notification strategy by name"""
        self.strategies = [s for s in self.strategies if s.name != strategy_name]
        logger.info(f"Removed notification strategy: {strategy_name}")
    
    async def notify_supervisor_response(self, event: SupervisorResponseEvent) -> List[NotificationResult]:
        """
        Send notifications via all registered strategies
        
        Returns list of results from each strategy
        """
        if not self.strategies:
            logger.warning("No notification strategies registered")
            return []
        
        results = []
        for strategy in self.strategies:
            try:
                result = strategy.send(event)
                results.append(result)
                
                if result.success:
                    logger.debug(f"✅ {strategy.name} notification sent successfully")
                else:
                    logger.warning(f"⚠️ {strategy.name} notification failed: {result.error}")
            except Exception as e:
                logger.error(f"❌ Error in {strategy.name} notification: {e}", exc_info=True)
                results.append(NotificationResult(
                    success=False,
                    message=f"Exception in {strategy.name}",
                    error=str(e)
                ))
        
        return results
    
    @classmethod
    def create_default(cls) -> "NotificationManager":
        """
        Factory method - create default notification manager
        
        Currently includes only console logging
        Easy to extend with SMS, email, etc.
        """
        from app.core.notifications.console_notifier import ConsoleNotifier
        return cls([ConsoleNotifier()])
