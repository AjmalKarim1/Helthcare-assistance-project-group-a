"""
Demo Script for Mental Health Chatbot
Showcases key features and capabilities
"""

import os
import sys
import time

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
import json


def print_section(title):
    """Print section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def print_result(result):
    """Print chatbot result"""
    print(f"Intent: {result.get('intent')} (Confidence: {result.get('confidence', 0):.2f})")
    
    symptoms = result.get('symptoms', [])
    if symptoms:
        print(f"Symptoms Detected: {', '.join(symptoms)}")
    
    diagnosis = result.get('diagnosis')
    if diagnosis and isinstance(diagnosis, dict):
        print(f"\nDiagnosis:")
        print(f"  Condition: {diagnosis.get('condition')}")
        print(f"  Confidence: {diagnosis.get('confidence', 0):.0%}")
        print(f"  Severity: {diagnosis.get('severity', 'unknown').title()}")
        
        treatments = diagnosis.get('treatments', [])
        if treatments:
            print(f"  Suggested Treatments:")
            for treatment in treatments[:3]:
                print(f"    • {treatment}")
    
    print(f"\nResponse: {result.get('response')}")
    print("-" * 70)


def initialize_system():
    """Initialize the chatbot system"""
    # Paths
    kb_path = os.path.join('data', 'knowledge_base.json')
    intents_path = os.path.join('data', 'intents.json')
    model_path = os.path.join('models', 'intent_classifier.pkl')
    
    # Check if model exists
    if not os.path.exists(model_path):
        print("Training model...")
        from ml_models.train import train_intent_classifier
        train_intent_classifier()
    
    # Load components
    knowledge_base = KnowledgeBase(kb_path)
    diagnostic_planner = DiagnosticPlanner(knowledge_base)
    intent_classifier = IntentClassifier(model_path)
    symptom_extractor = SymptomExtractor(kb_path)
    diagnostic_system = DiagnosticSystem(knowledge_base, diagnostic_planner)
    
    # Create agents
    nlp_agent = NLPAgent(intent_classifier, symptom_extractor)
    diagnosis_agent = DiagnosisAgent(knowledge_base, diagnostic_system)
    
    with open(intents_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        intent_responses = {intent['tag']: intent['responses'] for intent in data['intents']}
    
    response_agent = ResponseAgent(intent_responses)
    
    # Create coordinator
    coordinator = CoordinatorAgent()
    coordinator.register_agent('nlp', nlp_agent)
    coordinator.register_agent('diagnosis', diagnosis_agent)
    coordinator.register_agent('response', response_agent)
    
    return coordinator, knowledge_base, diagnostic_planner


def demo_basic_interaction(coordinator):
    """Demo 1: Basic Interaction"""
    print_section("DEMO 1: Basic Interaction")
    
    test_cases = [
        "Hello, I need help",
        "Thank you for your support",
        "Goodbye"
    ]
    
    for user_input in test_cases:
        print(f"User: {user_input}")
        result = coordinator.process(user_input)
        print(f"Bot: {result.get('response')}\n")
        time.sleep(1)


def demo_symptom_detection(coordinator):
    """Demo 2: Symptom Detection"""
    print_section("DEMO 2: Symptom Detection and Extraction")
    
    test_cases = [
        "I'm feeling really sad and I can't sleep at night",
        "I'm constantly worried and anxious about everything",
        "I keep having panic attacks and my heart races"
    ]
    
    for user_input in test_cases:
        print(f"User: {user_input}\n")
        result = coordinator.process(user_input)
        print_result(result)
        time.sleep(1)


def demo_diagnosis(coordinator):
    """Demo 3: Mental Health Diagnosis"""
    print_section("DEMO 3: Mental Health Diagnosis")
    
    print("Scenario: User describes symptoms of depression\n")
    
    user_inputs = [
        "I've been feeling really sad for weeks",
        "I have no energy and I'm tired all the time",
        "I lost interest in things I used to enjoy"
    ]
    
    for user_input in user_inputs:
        print(f"User: {user_input}\n")
        result = coordinator.process(user_input)
        print_result(result)
        time.sleep(1)


def demo_crisis_handling(coordinator):
    """Demo 4: Crisis Detection"""
    print_section("DEMO 4: Crisis Detection and Intervention")
    
    print("⚠️  IMPORTANT: Crisis detection demonstration\n")
    
    user_input = "I've been thinking about ending it all"
    print(f"User: {user_input}\n")
    result = coordinator.process(user_input)
    print_result(result)


def demo_knowledge_graph(diagnostic_planner):
    """Demo 5: Knowledge Graph Analysis"""
    print_section("DEMO 5: Knowledge Graph Analysis")
    
    print("Knowledge Graph Statistics:")
    print(f"  Total Nodes: {len(diagnostic_planner.graph.nodes)}")
    print(f"  Total Edges: {len(diagnostic_planner.graph.edges)}")
    
    # Symptom importance
    print("\nTop 5 Most Important Symptoms (by centrality):")
    importance = diagnostic_planner.analyze_symptom_importance()
    sorted_symptoms = sorted(importance.items(), key=lambda x: x[1], reverse=True)
    for symptom, score in sorted_symptoms[:5]:
        print(f"  • {symptom}: {score:.3f}")
    
    # Treatment path example
    print("\nExample Treatment Path (Depression):")
    treatments = diagnostic_planner.find_treatment_plan('depression')
    for i, treatment in enumerate(treatments[:5], 1):
        print(f"  {i}. {treatment}")


def demo_multi_agent_system(coordinator):
    """Demo 6: Multi-Agent System"""
    print_section("DEMO 6: Multi-Agent System Collaboration")
    
    print("User Input → NLP Agent → Diagnosis Agent → Response Agent → Output\n")
    
    user_input = "I can't concentrate and I'm always restless"
    print(f"User Input: {user_input}\n")
    
    result = coordinator.process(user_input)
    
    print("Agent Pipeline:")
    print(f"  1. NLP Agent:")
    print(f"     - Intent: {result.get('intent')}")
    print(f"     - Symptoms: {', '.join(result.get('symptoms', []))}")
    print(f"     - Confidence: {result.get('confidence', 0):.2f}")
    
    diagnosis = result.get('diagnosis')
    if diagnosis:
        print(f"\n  2. Diagnosis Agent:")
        print(f"     - Condition: {diagnosis.get('condition')}")
        print(f"     - Confidence: {diagnosis.get('confidence', 0):.0%}")
        print(f"     - Severity: {diagnosis.get('severity')}")
    
    print(f"\n  3. Response Agent:")
    print(f"     - Generated Response: {result.get('response')[:100]}...")


def demo_statistics(knowledge_base):
    """Demo 7: System Statistics"""
    print_section("DEMO 7: System Statistics")
    
    print("Knowledge Base Coverage:")
    print(f"  Mental Health Conditions: {len(knowledge_base.conditions)}")
    print(f"  Total Symptoms: {len(knowledge_base.get_all_symptoms())}")
    
    print("\nConditions in Knowledge Base:")
    for condition in knowledge_base.conditions:
        print(f"  • {condition['name']} ({condition['category']})")
        print(f"    Symptoms: {len(condition['symptoms'])}")
        print(f"    Treatments: {len(condition['treatments'])}")


def main():
    """Main demo function"""
    print("\n" + "=" * 70)
    print("  MENTAL HEALTH CHATBOT - INTERACTIVE DEMO")
    print("  Final Year Project")
    print("=" * 70)
    
    print("\nInitializing system...")
    coordinator, knowledge_base, diagnostic_planner = initialize_system()
    print("✓ System initialized successfully\n")
    
    input("Press Enter to start the demo...")
    
    try:
        # Run all demos
        demo_basic_interaction(coordinator)
        input("\nPress Enter to continue...")
        
        demo_symptom_detection(coordinator)
        input("\nPress Enter to continue...")
        
        demo_diagnosis(coordinator)
        input("\nPress Enter to continue...")
        
        demo_crisis_handling(coordinator)
        input("\nPress Enter to continue...")
        
        demo_knowledge_graph(diagnostic_planner)
        input("\nPress Enter to continue...")
        
        demo_multi_agent_system(coordinator)
        input("\nPress Enter to continue...")
        
        demo_statistics(knowledge_base)
        
        print_section("DEMO COMPLETE")
        print("Thank you for watching the demonstration!")
        print("\nTo run the full chatbot:")
        print("  - GUI: python main.py --interface gui")
        print("  - CLI: python main.py --interface cli")
        print("\nTo evaluate the system:")
        print("  - python evaluation/evaluate.py")
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Goodbye!")


if __name__ == "__main__":
    main()

