"""
Greeting manager - handles initial customer greeting
Strategy Pattern for different greeting styles
"""
from typing import Protocol
from app.core.business_config import BusinessConfig


class GreetingStrategy(Protocol):
    """Protocol for greeting strategies"""
    
    def generate_greeting(self, config: BusinessConfig) -> str:
        """Generate greeting message"""
        ...


class FriendlyGreetingStrategy:
    """Professional, concise greeting strategy"""
    
    def generate_greeting(self, config: BusinessConfig) -> str:
        """Generate professional, short greeting that clearly identifies the business"""
        return (
            f"Thank you for calling {config.business.name}. "
            f"This is your AI receptionist. How may I assist you today?"
        )


class ProfessionalGreetingStrategy:
    """Professional greeting strategy"""
    
    def generate_greeting(self, config: BusinessConfig) -> str:
        """Generate professional greeting"""
        return (
            f"Good day. You've reached {config.business.name}. "
            f"This is your AI receptionist. How may I help you?"
        )


class EnthusiasticGreetingStrategy:
    """Very enthusiastic, energetic greeting strategy"""
    
    def generate_greeting(self, config: BusinessConfig) -> str:
        """Generate very enthusiastic greeting"""
        return (
            f"Hi there! Welcome to {config.business.name}! "
            f"We're so excited you reached out! I'm your virtual assistant, "
            f"and I absolutely love helping our customers. "
            f"Whether you need info about our amazing services, want to check our hours, "
            f"or are looking to book an appointment, I'm here for you! "
            f"What brings you in today?"
        )


class GreetingManager:
    """
    Manages greeting generation
    
    Uses Strategy Pattern - can swap greeting styles
    """
    
    def __init__(self, strategy: GreetingStrategy):
        self.strategy = strategy
    
    def get_greeting(self, config: BusinessConfig) -> str:
        """Get greeting using current strategy"""
        return self.strategy.generate_greeting(config)
    
    @classmethod
    def create_default(cls) -> "GreetingManager":
        """Factory method for default greeting manager - uses friendly strategy"""
        return cls(FriendlyGreetingStrategy())
    
    @classmethod
    def create_enthusiastic(cls) -> "GreetingManager":
        """Factory method for enthusiastic greeting"""
        return cls(EnthusiasticGreetingStrategy())
