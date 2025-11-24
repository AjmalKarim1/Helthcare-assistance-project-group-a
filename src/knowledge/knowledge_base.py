"""
Knowledge Base Module
Manages mental health conditions, symptoms, and treatments
"""

import json
from typing import List, Dict, Any, Set


class KnowledgeBase:
    """
    Manages mental health knowledge base
    """
    
    def __init__(self, kb_path: str):
        """
        Initialize knowledge base
        
        Args:
            kb_path (str): Path to knowledge base JSON
        """
        self.kb_path = kb_path
        self.conditions = []
        self.symptoms_index = {}
        self.load_knowledge_base()
    
    def load_knowledge_base(self):
        """Load knowledge base from JSON file"""
        try:
            with open(self.kb_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.conditions = data.get('mental_health_conditions', [])
                self._build_symptom_index()
            print(f"Loaded {len(self.conditions)} conditions from knowledge base")
        except Exception as e:
            print(f"Error loading knowledge base: {e}")
    
    def _build_symptom_index(self):
        """Build index mapping symptoms to conditions"""
        self.symptoms_index = {}
        for condition in self.conditions:
            condition_id = condition['id']
            for symptom in condition.get('symptoms', []):
                if symptom not in self.symptoms_index:
                    self.symptoms_index[symptom] = []
                self.symptoms_index[symptom].append(condition_id)
    
    def get_condition_by_id(self, condition_id: str) -> Dict:
        """
        Get condition details by ID
        
        Args:
            condition_id (str): Condition ID
            
        Returns:
            dict: Condition details
        """
        for condition in self.conditions:
            if condition['id'] == condition_id:
                return condition
        return None
    
    def get_conditions_by_symptoms(self, symptoms: List[str]) -> List[Dict]:
        """
        Find conditions matching given symptoms
        
        Args:
            symptoms (list): List of symptoms
            
        Returns:
            list: Matching conditions with scores
        """
        condition_scores = {}
        
        for symptom in symptoms:
            # Find conditions associated with this symptom
            related_conditions = self.symptoms_index.get(symptom, [])
            for condition_id in related_conditions:
                if condition_id not in condition_scores:
                    condition_scores[condition_id] = 0
                condition_scores[condition_id] += 1
        
        # Get condition details and sort by score
        results = []
        for condition_id, score in condition_scores.items():
            condition = self.get_condition_by_id(condition_id)
            if condition:
                total_symptoms = len(condition.get('symptoms', []))
                match_percentage = (score / total_symptoms) * 100
                results.append({
                    'condition': condition,
                    'matched_symptoms': score,
                    'total_symptoms': total_symptoms,
                    'match_percentage': match_percentage
                })
        
        # Sort by match percentage
        results.sort(key=lambda x: x['match_percentage'], reverse=True)
        
        return results
    
    def get_all_symptoms(self) -> Set[str]:
        """
        Get all symptoms from knowledge base
        
        Returns:
            set: All symptoms
        """
        symptoms = set()
        for condition in self.conditions:
            symptoms.update(condition.get('symptoms', []))
        return symptoms
    
    def get_treatments(self, condition_id: str) -> List[str]:
        """
        Get treatments for a condition
        
        Args:
            condition_id (str): Condition ID
            
        Returns:
            list: Treatment options
        """
        condition = self.get_condition_by_id(condition_id)
        if condition:
            return condition.get('treatments', [])
        return []
    
    def search_conditions(self, query: str) -> List[Dict]:
        """
        Search conditions by name or description
        
        Args:
            query (str): Search query
            
        Returns:
            list: Matching conditions
        """
        query_lower = query.lower()
        results = []
        
        for condition in self.conditions:
            name = condition.get('name', '').lower()
            description = condition.get('description', '').lower()
            
            if query_lower in name or query_lower in description:
                results.append(condition)
        
        return results

