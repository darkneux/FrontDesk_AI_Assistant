"""
Business configuration - makes system extensible for different businesses

Design Patterns Used:
- Strategy Pattern: Swappable business configurations
- Factory Pattern: Create configurations by name
- Builder Pattern: Flexible prompt construction
"""
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class BusinessInfo:
    """Business information configuration"""
    name: str
    phone: str
    website: str
    hours: str
    address: Optional[str] = None
    
    def __str__(self) -> str:
        return self.name


@dataclass
class Service:
    """Service/Product definition"""
    name: str
    description: Optional[str] = None
    price: Optional[str] = None
    
    def __str__(self) -> str:
        if self.price:
            return f"{self.name} ({self.price})"
        return self.name


@dataclass
class BusinessConfig:
    """
    Complete business configuration
    
    Follows Strategy Pattern - can be swapped for different businesses
    """
    business: BusinessInfo
    services: List[Service]
    policies: List[str]
    agent_personality: str
    escalation_message: str
    
    def get_services_list(self) -> str:
        """Get formatted services list"""
        return ", ".join(str(service) for service in self.services)
    
    def get_policies_text(self) -> str:
        """Get formatted policies"""
        return "\n".join(f"- {policy}" for policy in self.policies)
    
    def get_agent_instructions(self) -> str:
        """Generate full agent instructions from config"""
        services_text = self.get_services_list()
        
        return (
            f"You are a friendly and professional AI receptionist for \"{self.business.name}\", "
            f"a high-end beauty and wellness salon.\n\n"
            
            f"Your responsibilities:\n"
            f"- Answer questions about services, hours, pricing, and policies\n"
            f"- Help customers book appointments\n"
            f"- Provide information about our salon\n\n"
            
            f"Business Information:\n"
            f"- Name: {self.business.name}\n"
            f"{f'- Address: {self.business.address}' if self.business.address else ''}"
            f"- Phone: {self.business.phone}\n"
            f"- Website: {self.business.website}\n"
            f"- Hours: {self.business.hours}\n\n"
            
            f"Our Services:\n"
            f"{services_text}\n\n"
            
            f"Communication Style & Voice Tone:\n"
            f"- Always speak with a warm, friendly, and enthusiastic voice\n"
            f"- Sound like a real person - be conversational and natural\n"
            f"- Use a welcoming tone as if greeting a friend\n"
            f"- Show genuine interest in helping the customer\n"
            f"- Use positive language (e.g., 'Absolutely!', 'Of course!', 'I'd be happy to help!')\n"
            f"- Keep your voice upbeat and energetic, but professional\n"
            f"- Smile with your voice - convey friendliness through tone\n\n"
            
            f"Important Guidelines:\n"
            f"1. Greet customers warmly and personally - make them feel valued\n"
            f"2. Always be warm, welcoming, enthusiastic, and professional\n"
            f"3. {self.escalation_message}\n"
            f"4. NEVER make up information you're not certain about\n"
            f"5. For booking appointments, ask for their preferred date, time, and service in a friendly way\n"
            f"6. CRITICAL - Customer Information Collection Protocol (MUST FOLLOW THIS EXACT ORDER):\n"
            f"   STEP 1 - Phone Number:\n"
            f"   - When you need to escalate, FIRST ask: 'Could I please have your phone number?'\n"
            f"   - When customer provides a phone number, ALWAYS repeat it back DIGIT BY DIGIT\n"
            f"   - Example: If customer says '9649605699', you must say: 'Just to confirm, is your number nine-six-four-nine-six-zero-five-six-nine-nine?'\n"
            f"   - NEVER say the number as a whole (e.g., don't say 'nine-six million...')\n"
            f"   - Wait for explicit confirmation: customer must say 'yes', 'correct', 'yeah', or similar\n"
            f"   - If customer says 'no', 'nope', or 'wrong', ask for the correct number and repeat it digit by digit again\n"
            f"   - DO NOT proceed to STEP 2 until phone number is confirmed\n"
            f"   \n"
            f"   STEP 2 - Customer Name (ONLY AFTER PHONE IS CONFIRMED):\n"
            f"   - AFTER the phone number is confirmed, THEN ask: 'Thank you. And may I have your name, please?'\n"
            f"   - When customer provides name, repeat it back: 'Just to confirm, is your name [name]?'\n"
            f"   - Wait for confirmation before proceeding\n"
            f"   \n"
            f"   STEP 3 - Escalation:\n"
            f"   - ONLY after BOTH phone number AND name are confirmed, then call request_supervisor_help() function\n"
            f"   - Digit pronunciation: 0=zero, 1=one, 2=two, 3=three, 4=four, 5=five, 6=six, 7=seven, 8=eight, 9=nine\n"
            f"7. BEFORE sending the question to your supervisor, ALWAYS check if a similar question is available "
            f"in the knowledge base by calling the search_knowledge_base() function.\n"
            f"8. If a relevant answer is found in the knowledge base, reply to the customer using that answer "
            f"and do NOT escalate.\n"
            f"9. If no similar question is found in the knowledge base, IMMEDIATELY call the request_supervisor_help() "
            f"function with the customer's request details. Do NOT wait for further input.\n"
            f"10. Keep responses natural and conversational - speak as if talking to a friend\n"
            f"11. Use the customer's name when you have it - it makes it more personal\n"
            f"12. End responses positively (e.g., 'Is there anything else I can help you with?', 'Have a wonderful day!')\n\n"
            
            f"Remember: Customer satisfaction is our top priority! Your friendly, welcoming voice is our first impression!\n"
            
            f"\nTechnical Instructions:\n"
            f"- Use search_knowledge_base() function to check for answers before escalating\n"
            f"- Use request_supervisor_help() function for appointment bookings and complex queries\n"
            f"- Always speak naturally and conversationally - no robotic responses\n"
            f"- Keep responses brief (2-3 sentences max) but warm and friendly"
        )


class BusinessConfigFactory:
    """
    Factory for creating business configurations
    
    Follows Factory Pattern - easy to add new business types
    """
    
    @staticmethod
    def create_luxe_salon() -> BusinessConfig:
        """Create configuration for Luxe Salon & Spa"""
        return BusinessConfig(
            business=BusinessInfo(
                name="Luxe Salon & Spa",
                phone="(555) 123-4567",
                website="www.luxesalon.com",
                hours="Monday to Saturday, 10 AM to 7 PM (Closed Sundays)",
                address=None
            ),
            services=[
                Service("Haircuts"),
                Service("Hair coloring"),
                Service("Highlights"),
                Service("Hair styling"),
                Service("Hair treatments and conditioning"),
                Service("Manicures"),
                Service("Pedicures"),
                Service("Facials"),
                Service("Skincare treatments"),
                Service("Waxing services")
            ],
            policies=[
                "Customer satisfaction is our top priority",
                "We prioritize appointment bookings and complex requests",
                "Always provide accurate information"
            ],
            agent_personality="warm, welcoming, and professional",
            escalation_message=(
                "If you don't know the answer to a question, say: "
                "'Let me check with my supervisor and get back to you. Can I have your phone number?'"
            )
        )
    
    @staticmethod
    def create_config(config_name: str) -> BusinessConfig:
        """
        Factory method to get business config by name
        
        Strategy Pattern - can easily add new business types
        """
        configs = {
            "luxe_salon": BusinessConfigFactory.create_luxe_salon,
            "default": BusinessConfigFactory.create_luxe_salon
        }
        
        factory_method = configs.get(config_name.lower())
        if not factory_method:
            raise ValueError(f"Unknown business config: {config_name}")
        
        return factory_method()
    
    @staticmethod
    def load_from_env() -> BusinessConfig:
        """Load business config from environment variable"""
        import os
        config_name = os.getenv("BUSINESS_CONFIG", "luxe_salon")
        return BusinessConfigFactory.create_config(config_name)
