"""
Base Agent Class
Defines the structure for all agents in the system
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the system
    """
    
    def __init__(self, name: str):
        """
        Initialize the base agent
        
        Args:
            name (str): Name of the agent
        """
        self.name = name
        self.state = {}
    
    @abstractmethod
    def process(self, input_data: Any) -> Any:
        """
        Process input and return output
        
        Args:
            input_data: Input to process
            
        Returns:
            Processed output
        """
        pass
    
    def get_state(self) -> Dict:
        """
        Get current agent state
        
        Returns:
            dict: Current state
        """
        return self.state
    
    def update_state(self, key: str, value: Any):
        """
        Update agent state
        
        Args:
            key (str): State key
            value: State value
        """
        self.state[key] = value
    
    def reset(self):
        """Reset agent state"""
        self.state = {}
    
    def __str__(self):
        return f"{self.__class__.__name__}(name={self.name})"

