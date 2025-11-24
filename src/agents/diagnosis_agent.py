"""
Diagnosis Agent
Analyzes symptoms and suggests possible mental health conditions
"""

from typing import Dict, Any, List
from .base_agent import BaseAgent


class DiagnosisAgent(BaseAgent):
    """
    Diagnoses mental health conditions based on symptoms
    """
    
    def __init__(self, knowledge_base, diagnostic_system):
        super().__init__("Diagnosis Agent")
        self.knowledge_base = knowledge_base
        self.diagnostic_system = diagnostic_system
        self.symptom_history = []
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze symptoms and provide diagnosis
        
        Args:
            input_data (dict): Contains symptoms and intent
            
        Returns:
            dict: Contains diagnosis, confidence, and treatment suggestions
        """
        symptoms = input_data.get("symptoms", [])
        intent = input_data.get("intent")
        
        # Add symptoms to history
        self.symptom_history.extend(symptoms)
        
        # Get diagnosis from diagnostic system
        diagnosis_result = self.diagnostic_system.diagnose(symptoms)
        
        result = {
            "condition": diagnosis_result.get("condition"),
            "confidence": diagnosis_result.get("confidence", 0.0),
            "treatments": diagnosis_result.get("treatments", []),
            "severity": diagnosis_result.get("severity", "unknown"),
            "all_symptoms": list(set(self.symptom_history))
        }
        
        # Update agent state
        self.update_state("current_diagnosis", result["condition"])
        self.update_state("symptom_count", len(self.symptom_history))
        
        return result
    
    def reset(self):
        """Reset diagnosis history"""
        super().reset()
        self.symptom_history = []

