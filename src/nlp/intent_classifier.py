"""
Intent Classification Module
Uses scikit-learn for intent classification
"""

import json
import pickle
from typing import Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from .preprocessor import TextPreprocessor


class IntentClassifier:
    """
    Classifies user intent using SVM and TF-IDF
    """
    
    def __init__(self, model_path: str = None):
        """
        Initialize intent classifier
        
        Args:
            model_path (str): Path to saved model (optional)
        """
        self.preprocessor = TextPreprocessor()
        self.model = None
        self.intents_map = {}
        
        if model_path:
            self.load_model(model_path)
    
    def train(self, intents_path: str):
        """
        Train the intent classifier
        
        Args:
            intents_path (str): Path to intents JSON file
        """
        # Load training data
        X_train, y_train = self._load_training_data(intents_path)
        
        # Create pipeline
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=1000,
                ngram_range=(1, 2)
            )),
            ('clf', SVC(
                kernel='linear',
                probability=True,
                random_state=42
            ))
        ])
        
        # Train model
        self.model.fit(X_train, y_train)
        print(f"Model trained on {len(X_train)} examples")
    
    def _load_training_data(self, intents_path: str) -> Tuple[list, list]:
        """
        Load training data from intents file
        
        Args:
            intents_path (str): Path to intents JSON
            
        Returns:
            tuple: (patterns, labels)
        """
        patterns = []
        labels = []
        
        try:
            with open(intents_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                for intent in data.get('intents', []):
                    tag = intent['tag']
                    self.intents_map[tag] = intent.get('responses', [])
                    
                    for pattern in intent.get('patterns', []):
                        # Preprocess pattern
                        processed = self.preprocessor.preprocess_text(pattern)
                        patterns.append(processed)
                        labels.append(tag)
        
        except Exception as e:
            print(f"Error loading intents: {e}")
        
        return patterns, labels
    
    def predict(self, text: str) -> Tuple[str, float]:
        """
        Predict intent for given text
        
        Args:
            text (str): Input text
            
        Returns:
            tuple: (intent, confidence)
        """
        if not self.model:
            return "unknown", 0.0
        
        # Preprocess text
        processed_text = self.preprocessor.preprocess_text(text)
        
        # Predict
        intent = self.model.predict([processed_text])[0]
        
        # Get confidence
        probabilities = self.model.predict_proba([processed_text])[0]
        confidence = max(probabilities)
        
        return intent, confidence
    
    def save_model(self, path: str):
        """
        Save trained model
        
        Args:
            path (str): Save path
        """
        with open(path, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'intents_map': self.intents_map
            }, f)
        print(f"Model saved to {path}")
    
    def load_model(self, path: str):
        """
        Load trained model
        
        Args:
            path (str): Model path
        """
        try:
            with open(path, 'rb') as f:
                data = pickle.load(f)
                self.model = data['model']
                self.intents_map = data['intents_map']
            print(f"Model loaded from {path}")
        except Exception as e:
            print(f"Error loading model: {e}")

