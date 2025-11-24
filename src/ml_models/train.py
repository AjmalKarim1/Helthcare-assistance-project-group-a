"""
Training Script for ML Models
Trains intent classifier and saves the model
"""

import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from nlp.intent_classifier import IntentClassifier


def train_intent_classifier():
    """Train and save the intent classifier"""
    
    print("=" * 50)
    print("Training Intent Classifier")
    print("=" * 50)
    
    # Paths
    intents_path = os.path.join('data', 'intents.json')
    model_save_path = os.path.join('models', 'intent_classifier.pkl')
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Initialize classifier
    classifier = IntentClassifier()
    
    # Train
    print("\nTraining model...")
    classifier.train(intents_path)
    
    # Save model
    print("\nSaving model...")
    classifier.save_model(model_save_path)
    
    print("\n" + "=" * 50)
    print("Training Complete!")
    print("=" * 50)
    
    # Test the model
    test_inputs = [
        "I'm feeling really sad",
        "I can't sleep at night",
        "I'm having panic attacks",
        "Hello",
        "Thank you for your help"
    ]
    
    print("\nTesting model:")
    for test_input in test_inputs:
        intent, confidence = classifier.predict(test_input)
        print(f"Input: '{test_input}'")
        print(f"  -> Intent: {intent} (confidence: {confidence:.2f})")
        print()


if __name__ == "__main__":
    train_intent_classifier()

