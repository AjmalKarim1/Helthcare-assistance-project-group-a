"""
Command-Line Interface for Mental Health Chatbot
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class CLIInterface:
    """
    Command-line interface for the chatbot
    """
    
    def __init__(self, coordinator_agent):
        """
        Initialize CLI interface
        
        Args:
            coordinator_agent: CoordinatorAgent instance
        """
        self.coordinator = coordinator_agent
        self.running = False
    
    def print_header(self):
        """Print welcome header"""
        print("\n" + "=" * 60)
        print("🧠 Mental Health Support Chatbot".center(60))
        print("=" * 60)
        print("\nWelcome! I'm here to support you and help identify")
        print("mental health concerns. Feel free to share what you're")
        print("experiencing.\n")
        print("Type 'quit' or 'exit' to end the conversation")
        print("Type 'help' for more information")
        print("=" * 60 + "\n")
    
    def print_help(self):
        """Print help information"""
        print("\n" + "-" * 60)
        print("HELP INFORMATION")
        print("-" * 60)
        print("This chatbot can help you:")
        print("  • Understand your feelings and symptoms")
        print("  • Identify potential mental health conditions")
        print("  • Suggest treatment options and coping strategies")
        print("  • Provide supportive conversation")
        print("\nCommands:")
        print("  quit/exit - End the conversation")
        print("  help      - Show this help message")
        print("  history   - Show conversation history")
        print("  clear     - Clear the screen")
        print("\nIMPORTANT: This is not a substitute for professional")
        print("medical advice. Please consult a healthcare provider")
        print("for proper diagnosis and treatment.")
        print("-" * 60 + "\n")
    
    def print_history(self):
        """Print conversation history"""
        history = self.coordinator.get_conversation_history()
        if not history:
            print("\nNo conversation history yet.\n")
            return
        
        print("\n" + "-" * 60)
        print("CONVERSATION HISTORY")
        print("-" * 60)
        for i, entry in enumerate(history, 1):
            print(f"\n[{i}] You: {entry['user']}")
            print(f"    Bot: {entry['bot'][:100]}...")
            if entry.get('diagnosis'):
                print(f"    Diagnosis: {entry['diagnosis'].get('condition', 'None')}")
        print("-" * 60 + "\n")
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_header()
    
    def format_response(self, result: dict) -> str:
        """
        Format the chatbot response
        
        Args:
            result (dict): Response from coordinator
            
        Returns:
            str: Formatted response
        """
        output = []
        
        # Main response
        output.append(f"\n{result.get('response', '')}\n")
        
        # Show intent and confidence
        intent = result.get('intent')
        confidence = result.get('confidence', 0)
        if intent and confidence > 0:
            output.append(f"[Intent: {intent}, Confidence: {confidence:.2f}]")
        
        # Show detected symptoms
        symptoms = result.get('symptoms', [])
        if symptoms:
            output.append(f"\nDetected symptoms: {', '.join(symptoms)}")
        
        # Show diagnosis if available
        diagnosis = result.get('diagnosis')
        if diagnosis and isinstance(diagnosis, dict):
            condition = diagnosis.get('condition')
            if condition:
                output.append(f"\n{'─' * 50}")
                output.append(f"Possible Condition: {condition}")
                output.append(f"Confidence: {diagnosis.get('confidence', 0):.0%}")
                output.append(f"Severity: {diagnosis.get('severity', 'unknown').title()}")
                
                treatments = diagnosis.get('treatments', [])
                if treatments:
                    output.append(f"\nSuggested Treatments:")
                    for treatment in treatments[:3]:
                        output.append(f"  • {treatment}")
                
                output.append(f"{'─' * 50}")
        
        return '\n'.join(output)
    
    def run(self):
        """Run the CLI interface"""
        self.running = True
        self.print_header()
        
        try:
            while self.running:
                # Get user input
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\nBot: Take care! Remember to reach out to a healthcare")
                    print("      professional if you need support.\n")
                    self.running = False
                    break
                
                elif user_input.lower() == 'help':
                    self.print_help()
                    continue
                
                elif user_input.lower() == 'history':
                    self.print_history()
                    continue
                
                elif user_input.lower() == 'clear':
                    self.clear_screen()
                    continue
                
                # Process input through coordinator
                result = self.coordinator.process(user_input)
                
                # Display response
                formatted_response = self.format_response(result)
                print(f"\nBot: {formatted_response}")
                
        except KeyboardInterrupt:
            print("\n\nConversation ended. Take care!")
        except Exception as e:
            print(f"\nError: {e}")
        finally:
            self.running = False

