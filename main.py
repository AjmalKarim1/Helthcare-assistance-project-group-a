"""
Mental Health Diagnosis Chatbot - Main Entry Point
Final Year Project

This is the main script to run the chatbot application
"""

import os
import sys
import argparse

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from agents.coordinator_agent import CoordinatorAgent
from agents.nlp_agent import NLPAgent
from agents.diagnosis_agent import DiagnosisAgent
from agents.response_agent import ResponseAgent
from nlp.intent_classifier import IntentClassifier
from nlp.symptom_extractor import SymptomExtractor
from knowledge.knowledge_base import KnowledgeBase
from planning.diagnostic_planner import DiagnosticPlanner
from ml_models.diagnostic_system import DiagnosticSystem
from interface.cli_interface import CLIInterface
from interface.gui_interface import GUIInterface
import json


def load_intent_responses(intents_path: str) -> dict:
    """
    Load intent responses from intents file
    
    Args:
        intents_path (str): Path to intents JSON
        
    Returns:
        dict: Intent to responses mapping
    """
    intent_responses = {}
    try:
        with open(intents_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for intent in data.get('intents', []):
                tag = intent['tag']
                responses = intent.get('responses', [])
                intent_responses[tag] = responses
    except Exception as e:
        print(f"Error loading intent responses: {e}")
    
    return intent_responses


def initialize_system():
    """
    Initialize all system components
    
    Returns:
        CoordinatorAgent: Initialized coordinator agent
    """
    print("=" * 60)
    print("Initializing Mental Health Chatbot System...")
    print("=" * 60)
    
    # Paths
    kb_path = os.path.join('data', 'knowledge_base.json')
    intents_path = os.path.join('data', 'intents.json')
    model_path = os.path.join('models', 'intent_classifier.pkl')
    
    # Check if model exists, if not train it
    if not os.path.exists(model_path):
        print("\n⚠️  Model not found. Training new model...")
        print("   This may take a moment...\n")
        from ml_models.train import train_intent_classifier
        train_intent_classifier()
    
    print("\n1. Loading Knowledge Base...")
    knowledge_base = KnowledgeBase(kb_path)
    
    print("2. Initializing Diagnostic Planner...")
    diagnostic_planner = DiagnosticPlanner(knowledge_base)
    
    print("3. Loading Intent Classifier...")
    intent_classifier = IntentClassifier(model_path)
    
    print("4. Initializing Symptom Extractor...")
    symptom_extractor = SymptomExtractor(kb_path)
    
    print("5. Creating Diagnostic System...")
    diagnostic_system = DiagnosticSystem(knowledge_base, diagnostic_planner)
    
    print("6. Setting up Agents...")
    
    # Create specialized agents
    nlp_agent = NLPAgent(intent_classifier, symptom_extractor)
    diagnosis_agent = DiagnosisAgent(knowledge_base, diagnostic_system)
    
    # Load intent responses
    intent_responses = load_intent_responses(intents_path)
    response_agent = ResponseAgent(intent_responses)
    
    # Create coordinator
    coordinator = CoordinatorAgent()
    coordinator.register_agent('nlp', nlp_agent)
    coordinator.register_agent('diagnosis', diagnosis_agent)
    coordinator.register_agent('response', response_agent)
    
    print("\n" + "=" * 60)
    print("✓ System Initialized Successfully!")
    print("=" * 60 + "\n")
    
    return coordinator


def main():
    """Main function"""
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Mental Health Diagnosis Chatbot'
    )
    parser.add_argument(
        '--interface',
        choices=['cli', 'gui'],
        default='gui',
        help='Interface type: cli (command-line) or gui (graphical)'
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize system
        coordinator = initialize_system()
        
        # Launch interface
        if args.interface == 'cli':
            print("Launching Command-Line Interface...\n")
            interface = CLIInterface(coordinator)
            interface.run()
        else:
            print("Launching Graphical User Interface...\n")
            interface = GUIInterface(coordinator)
            interface.run()
    
    except KeyboardInterrupt:
        print("\n\nShutting down... Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

