"""
Graphical User Interface for Mental Health Chatbot using Tkinter
"""

import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
from datetime import datetime
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class GUIInterface:
    """
    Tkinter-based GUI for the chatbot
    """
    
    def __init__(self, coordinator_agent):
        """
        Initialize GUI interface
        
        Args:
            coordinator_agent: CoordinatorAgent instance
        """
        self.coordinator = coordinator_agent
        self.window = tk.Tk()
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Window configuration
        self.window.title("Mental Health Support Chatbot")
        self.window.geometry("800x600")
        self.window.configure(bg='#f0f0f0')
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Header Frame
        header_frame = tk.Frame(self.window, bg='#4A90E2', height=80)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame,
            text="🧠 Mental Health Support Chatbot",
            font=('Arial', 18, 'bold'),
            bg='#4A90E2',
            fg='white',
            pady=20
        )
        title_label.pack()
        
        # Main container
        main_frame = tk.Frame(self.window, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Chat display area
        chat_frame = tk.Frame(main_frame, bg='white', relief=tk.RIDGE, bd=2)
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            font=('Arial', 11),
            bg='white',
            fg='#333333',
            padx=10,
            pady=10,
            state=tk.DISABLED
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure tags for formatting
        self.chat_display.tag_config('user', foreground='#2E86AB', font=('Arial', 11, 'bold'))
        self.chat_display.tag_config('bot', foreground='#06A77D', font=('Arial', 11, 'bold'))
        self.chat_display.tag_config('info', foreground='#888888', font=('Arial', 9, 'italic'))
        self.chat_display.tag_config('diagnosis', foreground='#D00000', font=('Arial', 10, 'bold'))
        
        # Input area
        input_frame = tk.Frame(main_frame, bg='#f0f0f0')
        input_frame.pack(fill=tk.X)
        
        # Input field
        self.input_field = tk.Text(
            input_frame,
            height=3,
            font=('Arial', 11),
            wrap=tk.WORD,
            relief=tk.RIDGE,
            bd=2
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Bind Enter key
        self.input_field.bind('<Return>', self.on_enter_pressed)
        
        # Button frame
        button_frame = tk.Frame(input_frame, bg='#f0f0f0')
        button_frame.pack(side=tk.RIGHT)
        
        # Send button
        send_button = tk.Button(
            button_frame,
            text="Send",
            command=self.send_message,
            font=('Arial', 11, 'bold'),
            bg='#4A90E2',
            fg='white',
            width=10,
            height=2,
            relief=tk.FLAT,
            cursor='hand2'
        )
        send_button.pack()
        
        # Bottom frame for additional buttons
        bottom_frame = tk.Frame(main_frame, bg='#f0f0f0')
        bottom_frame.pack(fill=tk.X, pady=(5, 0))
        
        # Clear button
        clear_button = tk.Button(
            bottom_frame,
            text="Clear Chat",
            command=self.clear_chat,
            font=('Arial', 9),
            bg='#E8E8E8',
            relief=tk.FLAT,
            cursor='hand2'
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        # Help button
        help_button = tk.Button(
            bottom_frame,
            text="Help",
            command=self.show_help,
            font=('Arial', 9),
            bg='#E8E8E8',
            relief=tk.FLAT,
            cursor='hand2'
        )
        help_button.pack(side=tk.LEFT, padx=5)
        
        # Disclaimer label
        disclaimer = tk.Label(
            bottom_frame,
            text="⚠️ Not a substitute for professional medical advice",
            font=('Arial', 8, 'italic'),
            bg='#f0f0f0',
            fg='#888888'
        )
        disclaimer.pack(side=tk.RIGHT, padx=5)
        
        # Display welcome message
        self.display_welcome_message()
    
    def display_welcome_message(self):
        """Display initial welcome message"""
        welcome_text = (
            "Welcome! I'm here to support you and help identify mental health concerns.\n"
            "Feel free to share what you're experiencing. Everything you say is confidential.\n\n"
            "How are you feeling today?"
        )
        self.add_message("Bot", welcome_text)
    
    def add_message(self, sender: str, message: str):
        """
        Add a message to the chat display
        
        Args:
            sender (str): 'User' or 'Bot'
            message (str): Message content
        """
        self.chat_display.config(state=tk.NORMAL)
        
        # Add timestamp
        timestamp = datetime.now().strftime("%H:%M")
        
        # Add sender and message
        if sender == "User":
            self.chat_display.insert(tk.END, f"\n[{timestamp}] You: ", 'user')
        else:
            self.chat_display.insert(tk.END, f"\n[{timestamp}] Bot: ", 'bot')
        
        self.chat_display.insert(tk.END, f"{message}\n")
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def add_diagnosis_info(self, diagnosis: dict):
        """
        Add diagnosis information to chat
        
        Args:
            diagnosis (dict): Diagnosis information
        """
        if not diagnosis or not isinstance(diagnosis, dict):
            return
        
        condition = diagnosis.get('condition')
        if not condition:
            return
        
        self.chat_display.config(state=tk.NORMAL)
        
        self.chat_display.insert(tk.END, "\n" + "─" * 50 + "\n", 'info')
        self.chat_display.insert(tk.END, "📋 DIAGNOSTIC INFORMATION\n", 'diagnosis')
        self.chat_display.insert(tk.END, f"Condition: {condition}\n")
        self.chat_display.insert(tk.END, f"Confidence: {diagnosis.get('confidence', 0):.0%}\n")
        self.chat_display.insert(tk.END, f"Severity: {diagnosis.get('severity', 'unknown').title()}\n")
        
        treatments = diagnosis.get('treatments', [])
        if treatments:
            self.chat_display.insert(tk.END, "\nSuggested Treatments:\n")
            for treatment in treatments[:3]:
                self.chat_display.insert(tk.END, f"  • {treatment}\n")
        
        self.chat_display.insert(tk.END, "─" * 50 + "\n", 'info')
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def send_message(self):
        """Handle sending a message"""
        # Get user input
        user_input = self.input_field.get("1.0", tk.END).strip()
        
        if not user_input:
            return
        
        # Clear input field
        self.input_field.delete("1.0", tk.END)
        
        # Display user message
        self.add_message("User", user_input)
        
        # Process through coordinator
        try:
            result = self.coordinator.process(user_input)
            
            # Display bot response
            response = result.get('response', 'I apologize, I had trouble processing that.')
            self.add_message("Bot", response)
            
            # Display diagnosis if available
            diagnosis = result.get('diagnosis')
            if diagnosis:
                self.add_diagnosis_info(diagnosis)
        
        except Exception as e:
            self.add_message("Bot", f"I encountered an error: {str(e)}")
    
    def on_enter_pressed(self, event):
        """Handle Enter key press"""
        if event.state & 0x1:  # Shift+Enter for new line
            return
        else:
            self.send_message()
            return 'break'  # Prevent default behavior
    
    def clear_chat(self):
        """Clear the chat display"""
        response = messagebox.askyesno(
            "Clear Chat",
            "Are you sure you want to clear the chat history?"
        )
        if response:
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete("1.0", tk.END)
            self.chat_display.config(state=tk.DISABLED)
            self.coordinator.reset_conversation()
            self.display_welcome_message()
    
    def show_help(self):
        """Show help information"""
        help_text = (
            "Mental Health Support Chatbot\n\n"
            "This chatbot can help you:\n"
            "• Understand your feelings and symptoms\n"
            "• Identify potential mental health conditions\n"
            "• Suggest treatment options and strategies\n"
            "• Provide supportive conversation\n\n"
            "How to use:\n"
            "• Type your message in the text box\n"
            "• Press Enter or click Send\n"
            "• Use Shift+Enter for new lines\n\n"
            "IMPORTANT:\n"
            "This is not a substitute for professional medical advice.\n"
            "Please consult a healthcare provider for proper diagnosis\n"
            "and treatment."
        )
        messagebox.showinfo("Help", help_text)
    
    def run(self):
        """Run the GUI application"""
        self.window.mainloop()

