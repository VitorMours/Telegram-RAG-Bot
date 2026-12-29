from enum import Enum 


class PromptType(Enum):
    """Enum for different types of prompts."""
    SYSTEM = "system"
    USER = "user"