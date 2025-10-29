"""
Prompt builder using Builder Pattern
Makes agent instructions configurable and extensible
"""
from typing import Optional, List
from app.core.business_config import BusinessConfig


class AgentPromptBuilder:
    """
    Builder Pattern for constructing agent prompts
    
    Allows flexible prompt construction with different components
    """
    
    def __init__(self, config: BusinessConfig):
        self.config = config
        self.additional_instructions: List[str] = []
        self.custom_rules: List[str] = []
    
    def add_custom_rule(self, rule: str) -> "AgentPromptBuilder":
        """Add custom business rule (Fluent interface)"""
        self.custom_rules.append(rule)
        return self
    
    def add_instruction(self, instruction: str) -> "AgentPromptBuilder":
        """Add additional instruction (Fluent interface)"""
        self.additional_instructions.append(instruction)
        return self
    
    def build(self) -> str:
        """Build complete prompt"""
        base_instructions = self.config.get_agent_instructions()
        
        # Add custom rules if any
        if self.custom_rules:
            custom_rules_text = "\n\nAdditional Rules:\n" + "\n".join(
                f"- {rule}" for rule in self.custom_rules
            )
        else:
            custom_rules_text = ""
        
        # Add additional instructions if any
        if self.additional_instructions:
            additional_text = "\n\nAdditional Instructions:\n" + "\n".join(
                f"- {inst}" for inst in self.additional_instructions
            )
        else:
            additional_text = ""
        
        return base_instructions + custom_rules_text + additional_text
    
    @classmethod
    def from_config(cls, config: BusinessConfig) -> "AgentPromptBuilder":
        """Factory method to create builder from config"""
        return cls(config)
