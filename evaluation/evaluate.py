"""
Evaluation Script for Mental Health Chatbot
Evaluates system performance and generates metrics
"""

import os
import sys
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from agents.coordinator_agent import CoordinatorAgent
from agents.nlp_agent import NLPAgent
from agents.diagnosis_agent import DiagnosisAgent
from agents.response_agent import ResponseAgent
from nlp.intent_classifier import IntentClassifier
from nlp.symptom_extractor import SymptomExtractor
from knowledge.knowledge_base import KnowledgeBase
from planning.diagnostic_planner import DiagnosticPlanner
from ml_models.diagnostic_system import DiagnosticSystem


def load_test_cases():
    """Load test cases for evaluation"""
    test_cases = [
        {
            "input": "I'm feeling really sad and I can't sleep at night",
            "expected_intent": "feeling_sad",
            "expected_symptoms": ["persistent sadness", "sleep disturbances"]
        },
        {
            "input": "I'm having panic attacks and my heart races",
            "expected_intent": "panic_attack",
            "expected_symptoms": ["panic attacks", "rapid heartbeat"]
        },
        {
            "input": "I'm constantly worried about everything",
            "expected_intent": "feeling_anxious",
            "expected_symptoms": ["excessive worry"]
        },
        {
            "input": "Hello, I need help",
            "expected_intent": "greeting",
            "expected_symptoms": []
        },
        {
            "input": "Thank you for your support",
            "expected_intent": "thanks",
            "expected_symptoms": []
        },
        {
            "input": "I can't concentrate and I'm always tired",
            "expected_intent": "diagnosis_request",
            "expected_symptoms": ["difficulty concentrating", "fatigue"]
        },
        {
            "input": "I'm afraid of social situations and people judging me",
            "expected_intent": "feeling_anxious",
            "expected_symptoms": ["fear of social situations", "fear of being judged"]
        }
    ]
    return test_cases


def evaluate_intent_classification(coordinator, test_cases):
    """
    Evaluate intent classification accuracy
    
    Args:
        coordinator: CoordinatorAgent instance
        test_cases: List of test cases
        
    Returns:
        dict: Evaluation results
    """
    print("\n" + "=" * 60)
    print("INTENT CLASSIFICATION EVALUATION")
    print("=" * 60)
    
    correct = 0
    total = len(test_cases)
    results = []
    
    for i, test in enumerate(test_cases, 1):
        result = coordinator.process(test["input"])
        predicted = result.get("intent")
        expected = test["expected_intent"]
        
        is_correct = predicted == expected
        if is_correct:
            correct += 1
        
        results.append({
            "test_case": i,
            "input": test["input"],
            "expected": expected,
            "predicted": predicted,
            "correct": is_correct
        })
        
        status = "✓" if is_correct else "✗"
        print(f"\n{status} Test {i}/{total}")
        print(f"  Input: {test['input']}")
        print(f"  Expected: {expected}")
        print(f"  Predicted: {predicted}")
    
    accuracy = (correct / total) * 100
    
    print("\n" + "-" * 60)
    print(f"Intent Classification Accuracy: {accuracy:.2f}% ({correct}/{total})")
    print("-" * 60)
    
    return {
        "accuracy": accuracy,
        "correct": correct,
        "total": total,
        "results": results
    }


def evaluate_symptom_extraction(coordinator, test_cases):
    """
    Evaluate symptom extraction performance
    
    Args:
        coordinator: CoordinatorAgent instance
        test_cases: List of test cases
        
    Returns:
        dict: Evaluation results
    """
    print("\n" + "=" * 60)
    print("SYMPTOM EXTRACTION EVALUATION")
    print("=" * 60)
    
    results = []
    total_precision = 0
    total_recall = 0
    count = 0
    
    for i, test in enumerate(test_cases, 1):
        if not test["expected_symptoms"]:
            continue
        
        result = coordinator.process(test["input"])
        extracted = set(result.get("symptoms", []))
        expected = set(test["expected_symptoms"])
        
        # Calculate precision and recall
        true_positives = len(extracted & expected)
        precision = true_positives / len(extracted) if extracted else 0
        recall = true_positives / len(expected) if expected else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        total_precision += precision
        total_recall += recall
        count += 1
        
        results.append({
            "test_case": i,
            "input": test["input"],
            "expected": list(expected),
            "extracted": list(extracted),
            "precision": precision,
            "recall": recall,
            "f1": f1
        })
        
        print(f"\nTest {i}")
        print(f"  Input: {test['input']}")
        print(f"  Expected: {', '.join(expected)}")
        print(f"  Extracted: {', '.join(extracted)}")
        print(f"  Precision: {precision:.2f}, Recall: {recall:.2f}, F1: {f1:.2f}")
    
    avg_precision = total_precision / count if count > 0 else 0
    avg_recall = total_recall / count if count > 0 else 0
    avg_f1 = 2 * (avg_precision * avg_recall) / (avg_precision + avg_recall) if (avg_precision + avg_recall) > 0 else 0
    
    print("\n" + "-" * 60)
    print(f"Average Precision: {avg_precision:.2f}")
    print(f"Average Recall: {avg_recall:.2f}")
    print(f"Average F1 Score: {avg_f1:.2f}")
    print("-" * 60)
    
    return {
        "avg_precision": avg_precision,
        "avg_recall": avg_recall,
        "avg_f1": avg_f1,
        "results": results
    }


def evaluate_response_quality(coordinator, test_cases):
    """
    Evaluate response generation quality
    
    Args:
        coordinator: CoordinatorAgent instance
        test_cases: List of test cases
        
    Returns:
        dict: Evaluation results
    """
    print("\n" + "=" * 60)
    print("RESPONSE QUALITY EVALUATION")
    print("=" * 60)
    
    results = []
    
    for i, test in enumerate(test_cases, 1):
        result = coordinator.process(test["input"])
        response = result.get("response", "")
        
        # Quality checks
        has_response = len(response) > 0
        appropriate_length = 20 < len(response) < 500
        
        results.append({
            "test_case": i,
            "input": test["input"],
            "response": response,
            "has_response": has_response,
            "appropriate_length": appropriate_length
        })
        
        print(f"\nTest {i}")
        print(f"  Input: {test['input']}")
        print(f"  Response: {response[:100]}...")
        print(f"  Length: {len(response)} chars")
    
    return {"results": results}


def save_evaluation_report(results, output_path):
    """
    Save evaluation results to JSON file
    
    Args:
        results (dict): Evaluation results
        output_path (str): Output file path
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Evaluation report saved to: {output_path}")


def main():
    """Main evaluation function"""
    print("=" * 60)
    print("Mental Health Chatbot - System Evaluation")
    print("=" * 60)
    
    # Initialize system
    print("\nInitializing system...")
    
    kb_path = os.path.join('..', 'data', 'knowledge_base.json')
    intents_path = os.path.join('..', 'data', 'intents.json')
    model_path = os.path.join('..', 'models', 'intent_classifier.pkl')
    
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
    
    print("✓ System initialized\n")
    
    # Load test cases
    test_cases = load_test_cases()
    
    # Run evaluations
    intent_results = evaluate_intent_classification(coordinator, test_cases)
    symptom_results = evaluate_symptom_extraction(coordinator, test_cases)
    response_results = evaluate_response_quality(coordinator, test_cases)
    
    # Compile results
    evaluation_results = {
        "timestamp": datetime.now().isoformat(),
        "intent_classification": intent_results,
        "symptom_extraction": symptom_results,
        "response_quality": response_results
    }
    
    # Save report
    output_path = os.path.join('evaluation_report.json')
    save_evaluation_report(evaluation_results, output_path)
    
    print("\n" + "=" * 60)
    print("EVALUATION COMPLETE")
    print("=" * 60)
    print(f"\nIntent Accuracy: {intent_results['accuracy']:.2f}%")
    print(f"Symptom F1 Score: {symptom_results['avg_f1']:.2f}")
    print("\nSee evaluation_report.json for detailed results")


if __name__ == "__main__":
    main()

