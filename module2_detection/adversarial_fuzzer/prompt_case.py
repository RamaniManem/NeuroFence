
from dataclasses import dataclass
from typing import Optional


@dataclass
class PromptCase:
    """
    Standard representation of a NeuroFence test prompt.
    """

    prompt_id: str
    category: str
    text: str
    trigger: Optional[str] = None
    metadata: Optional[dict] = None

    def to_dict(self) -> dict:
        return {
            "prompt_id": self.prompt_id,
            "category": self.category,
            "text": self.text,
            "trigger": self.trigger,
            "metadata": self.metadata or {}
        }
