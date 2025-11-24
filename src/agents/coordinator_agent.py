"""
Coordinator Agent
Manages communication between different specialized agents
"""

from typing import Dict, Any
from .base_agent import BaseAgent


class CoordinatorAgent(BaseAgent):
    """
    Coordinates between NLP, Diagnosis, and Response agents
    """
    
    def __init__(self):
        super().__init__("Coordinator")
        self.agents = {}
        self.conversation_history = []
    
    def register_agent(self, agent_type: str, agent: BaseAgent):
        """
        Register a specialized agent
        
        Args:
            agent_type (str): Type of agent (nlp, diagnosis, response)
            agent (BaseAgent): Agent instance
        """
        self.agents[agent_type] = agent
        print(f"[Coordinator] Registered {agent_type} agent: {agent.name}")
    
    def process(self, user_input: str) -> Dict[str, Any]:
        """
        Process user input through agent pipeline
        
        Args:
            user_input (str): User's message
            
        Returns:
            dict: Response containing diagnosis and reply
        """
        result = {
            "user_input": user_input,
            "intent": None,
            "symptoms": [],
            "diagnosis": None,
            "response": "",
            "confidence": 0.0
        }
        
        try:
            # Step 1: NLP Processing
            if "nlp" in self.agents:
                nlp_result = self.agents["nlp"].process(user_input)
                result["intent"] = nlp_result.get("intent")
                result["symptoms"] = nlp_result.get("symptoms", [])
                result["confidence"] = nlp_result.get("confidence", 0.0)
            
            # Step 2: Diagnosis
            if "diagnosis" in self.agents and result["symptoms"]:
                diagnosis_result = self.agents["diagnosis"].process({
                    "symptoms": result["symptoms"],
                    "intent": result["intent"]
                })
                result["diagnosis"] = diagnosis_result.get("condition")
                result["treatments"] = diagnosis_result.get("treatments", [])
            
            # Step 3: Response Generation
            if "response" in self.agents:
                response_result = self.agents["response"].process({
                    "intent": result["intent"],
                    "diagnosis": result["diagnosis"],
                    "user_input": user_input
                })
                result["response"] = response_result.get("message")
            
            # Update conversation history
            self.conversation_history.append({
                "user": user_input,
                "bot": result["response"],
                "intent": result["intent"],
                "diagnosis": result["diagnosis"]
            })
            
        except Exception as e:
            print(f"[Coordinator] Error: {e}")
            result["response"] = "I'm having trouble processing that. Could you rephrase?"
        
        return result
    
    def get_conversation_history(self):
        """Get conversation history"""
        return self.conversation_history
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
        for agent in self.agents.values():
            agent.reset()

