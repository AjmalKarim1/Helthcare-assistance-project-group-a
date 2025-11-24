"""
Diagnostic System
Combines ML and rule-based approaches for diagnosis
"""

from typing import List, Dict, Any


class DiagnosticSystem:
    """
    Diagnoses mental health conditions based on symptoms
    """
    
    def __init__(self, knowledge_base, diagnostic_planner):
        """
        Initialize diagnostic system
        
        Args:
            knowledge_base: KnowledgeBase instance
            diagnostic_planner: DiagnosticPlanner instance
        """
        self.knowledge_base = knowledge_base
        self.diagnostic_planner = diagnostic_planner
    
    def diagnose(self, symptoms: List[str]) -> Dict[str, Any]:
        """
        Diagnose condition based on symptoms
        
        Args:
            symptoms (list): List of symptoms
            
        Returns:
            dict: Diagnosis result
        """
        if not symptoms:
            return {
                'condition': None,
                'confidence': 0.0,
                'treatments': [],
                'severity': 'unknown'
            }
        
        # Get matching conditions from knowledge base
        matching_conditions = self.knowledge_base.get_conditions_by_symptoms(symptoms)
        
        if not matching_conditions:
            return {
                'condition': None,
                'confidence': 0.0,
                'treatments': [],
                'severity': 'unknown'
            }
        
        # Get the best match
        best_match = matching_conditions[0]
        condition = best_match['condition']
        
        # Calculate confidence based on symptom match
        confidence = min(best_match['match_percentage'] / 100.0, 1.0)
        
        # Get treatment plan using graph search
        treatments = self.diagnostic_planner.find_treatment_plan(condition['id'])
        
        # Determine severity
        severity = self._determine_severity(symptoms, condition)
        
        result = {
            'condition': condition['name'],
            'condition_id': condition['id'],
            'confidence': confidence,
            'treatments': treatments,
            'severity': severity,
            'matched_symptoms': best_match['matched_symptoms'],
            'total_symptoms': best_match['total_symptoms'],
            'description': condition.get('description', ''),
            'alternative_conditions': self._get_alternatives(matching_conditions[1:3])
        }
        
        return result
    
    def _determine_severity(self, symptoms: List[str], condition: Dict) -> str:
        """
        Determine severity based on number of symptoms
        
        Args:
            symptoms (list): User symptoms
            condition (dict): Condition details
            
        Returns:
            str: Severity level
        """
        total_symptoms = len(condition.get('symptoms', []))
        matched_count = len([s for s in symptoms if s in condition.get('symptoms', [])])
        
        match_ratio = matched_count / total_symptoms if total_symptoms > 0 else 0
        
        if match_ratio >= 0.7:
            return 'severe'
        elif match_ratio >= 0.4:
            return 'moderate'
        else:
            return 'mild'
    
    def _get_alternatives(self, alternatives: List[Dict]) -> List[Dict]:
        """
        Format alternative diagnoses
        
        Args:
            alternatives (list): Alternative conditions
            
        Returns:
            list: Formatted alternatives
        """
        result = []
        for alt in alternatives:
            if alt.get('condition'):
                result.append({
                    'name': alt['condition'].get('name'),
                    'match_percentage': alt['match_percentage']
                })
        return result
    
    def get_diagnostic_questions(self, current_symptoms: List[str]) -> List[str]:
        """
        Generate follow-up questions to improve diagnosis
        
        Args:
            current_symptoms (list): Currently identified symptoms
            
        Returns:
            list: Follow-up questions
        """
        questions = []
        
        # Get potential conditions
        matching_conditions = self.knowledge_base.get_conditions_by_symptoms(current_symptoms)
        
        if matching_conditions:
            # Get symptoms from top conditions that aren't yet reported
            top_condition = matching_conditions[0]['condition']
            all_symptoms = set(top_condition.get('symptoms', []))
            current_set = set(current_symptoms)
            missing_symptoms = all_symptoms - current_set
            
            # Generate questions for missing symptoms
            for symptom in list(missing_symptoms)[:3]:  # Ask about top 3
                questions.append(f"Have you been experiencing {symptom}?")
        
        return questions

