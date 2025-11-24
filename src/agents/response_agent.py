"""
Response Agent
Generates appropriate and empathetic responses
"""

import random
from typing import Dict, Any
from .base_agent import BaseAgent


class ResponseAgent(BaseAgent):
    """
    Generates contextual responses based on intent and diagnosis
    """
    
    def __init__(self, intent_responses):
        super().__init__("Response Agent")
        self.intent_responses = intent_responses
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate appropriate response
        
        Args:
            input_data (dict): Contains intent, diagnosis, user_input
            
        Returns:
            dict: Contains generated message
        """
        intent = input_data.get("intent")
        diagnosis = input_data.get("diagnosis")
        user_input = input_data.get("user_input", "")
        
        # Generate base response from intent
        base_response = self._get_intent_response(intent)
        
        # Add diagnosis information if available
        diagnosis_info = self._format_diagnosis(diagnosis)
        
        # Combine responses
        full_response = base_response
        if diagnosis_info:
            full_response += f"\n\n{diagnosis_info}"
        
        result = {
            "message": full_response,
            "intent": intent,
            "has_diagnosis": diagnosis is not None
        }
        
        return result
    
    def _get_intent_response(self, intent: str) -> str:
        """
        Get response for specific intent
        
        Args:
            intent (str): Detected intent
            
        Returns:
            str: Response message
        """
        if intent in self.intent_responses:
            responses = self.intent_responses[intent]
            return random.choice(responses)
        return "I'm here to help. Can you tell me more about what you're experiencing?"
    
    def _format_diagnosis(self, diagnosis: Dict) -> str:
        """
        Format diagnosis information
        
        Args:
            diagnosis (dict): Diagnosis information
            
        Returns:
            str: Formatted diagnosis message
        """
        if not diagnosis:
            return ""
        
        condition = diagnosis.get("condition")
        if not condition:
            return ""
        
        message = f"Based on the symptoms you've mentioned, you might be experiencing {condition}."
        
        treatments = diagnosis.get("treatments", [])
        if treatments:
            treatment_list = ", ".join(treatments[:3])
            message += f"\n\nSuggested approaches include: {treatment_list}."
        
        message += "\n\nPlease note: This is not a professional diagnosis. I recommend consulting with a licensed mental health professional for proper evaluation and treatment."
        
        return message

