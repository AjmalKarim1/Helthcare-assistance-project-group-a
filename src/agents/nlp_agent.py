"""
NLP Agent
Handles natural language processing tasks
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent


class NLPAgent(BaseAgent):
    """
    Processes user input to extract intent and symptoms
    """
    
    def __init__(self, intent_classifier, symptom_extractor):
        super().__init__("NLP Agent")
        self.intent_classifier = intent_classifier
        self.symptom_extractor = symptom_extractor
    
    def process(self, user_input: str) -> Dict[str, Any]:
        """
        Process user input to extract intent and symptoms
        
        Args:
            user_input (str): User's message
            
        Returns:
            dict: Contains intent, symptoms, and confidence
        """
        # Classify intent
        intent, confidence = self.intent_classifier.predict(user_input)
        
        # Extract symptoms
        symptoms = self.symptom_extractor.extract(user_input)
        
        result = {
            "intent": intent,
            "symptoms": symptoms,
            "confidence": confidence,
            "processed_text": user_input.lower().strip()
        }
        
        # Update agent state
        self.update_state("last_intent", intent)
        self.update_state("extracted_symptoms", symptoms)
        
        return result

