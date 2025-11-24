"""
Symptom Extraction Module
Extracts mental health symptoms from user input
"""

import json
import re
from typing import List, Set
from .preprocessor import TextPreprocessor


class SymptomExtractor:
    """
    Extracts mental health symptoms from text
    """
    
    def __init__(self, knowledge_base_path: str):
        """
        Initialize symptom extractor
        
        Args:
            knowledge_base_path (str): Path to knowledge base JSON
        """
        self.preprocessor = TextPreprocessor()
        self.symptoms = self._load_symptoms(knowledge_base_path)
        self.symptom_patterns = self._create_symptom_patterns()
    
    def _load_symptoms(self, kb_path: str) -> Set[str]:
        """
        Load symptoms from knowledge base
        
        Args:
            kb_path (str): Path to knowledge base
            
        Returns:
            set: Set of all symptoms
        """
        symptoms = set()
        try:
            with open(kb_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for condition in data.get('mental_health_conditions', []):
                    symptoms.update(condition.get('symptoms', []))
        except Exception as e:
            print(f"Error loading symptoms: {e}")
        
        return symptoms
    
    def _create_symptom_patterns(self) -> dict:
        """
        Create regex patterns for symptom matching
        
        Returns:
            dict: Symptom patterns
        """
        patterns = {}
        for symptom in self.symptoms:
            # Create variations of the symptom
            pattern = symptom.replace(' ', r'\s+')
            patterns[symptom] = re.compile(rf'\b{pattern}\b', re.IGNORECASE)
        
        return patterns
    
    def extract(self, text: str) -> List[str]:
        """
        Extract symptoms from text
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of detected symptoms
        """
        detected_symptoms = []
        
        # Preprocess text
        cleaned_text = self.preprocessor.clean_text(text)
        
        # Check for symptom patterns
        for symptom, pattern in self.symptom_patterns.items():
            if pattern.search(cleaned_text):
                detected_symptoms.append(symptom)
        
        # Additional keyword-based detection
        detected_symptoms.extend(self._keyword_extraction(cleaned_text))
        
        # Remove duplicates
        return list(set(detected_symptoms))
    
    def _keyword_extraction(self, text: str) -> List[str]:
        """
        Extract symptoms using keyword matching
        
        Args:
            text (str): Preprocessed text
            
        Returns:
            list: Detected symptoms
        """
        detected = []
        
        # Common mental health keywords and their associated symptoms
        keyword_map = {
            'sad': 'persistent sadness',
            'depressed': 'persistent sadness',
            'anxious': 'excessive worry',
            'worried': 'excessive worry',
            'panic': 'panic attacks',
            'sleep': 'sleep disturbances',
            'tired': 'fatigue',
            'exhausted': 'fatigue',
            'concentrate': 'difficulty concentrating',
            'focus': 'difficulty concentrating',
            'worthless': 'feelings of worthlessness',
            'hopeless': 'hopelessness',
            'nervous': 'nervousness',
            'restless': 'restlessness',
            'irritable': 'irritability',
            'angry': 'irritability'
        }
        
        text_lower = text.lower()
        for keyword, symptom in keyword_map.items():
            if keyword in text_lower:
                detected.append(symptom)
        
        return detected

