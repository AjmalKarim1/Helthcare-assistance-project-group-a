# Complete Usage Guide

## Table of Contents
1. [Installation](#installation)
2. [Training the Model](#training-the-model)
3. [Running the Chatbot](#running-the-chatbot)
4. [Using the CLI Interface](#using-the-cli-interface)
5. [Using the GUI Interface](#using-the-gui-interface)
6. [Running the Demo](#running-the-demo)
7. [Evaluation](#evaluation)
8. [Customization](#customization)
9. [Troubleshooting](#troubleshooting)

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Internet connection (for downloading NLTK data)

### Step 1: Clone or Download Project
```bash
cd Mental-Health-Chatbot-FYP
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download NLTK Data
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger')"
```

---

## Training the Model

Before first use, you need to train the intent classifier:

```bash
python src/ml_models/train.py
```

**What this does**:
- Loads intent patterns from `data/intents.json`
- Trains SVM classifier with TF-IDF features
- Saves trained model to `models/intent_classifier.pkl`
- Tests the model with sample inputs

**Expected Output**:
```
==================================================
Training Intent Classifier
==================================================

Training model...
Model trained on 100 examples

Saving model...
Model saved to models\intent_classifier.pkl

Testing model:
Input: 'I'm feeling really sad'
  -> Intent: feeling_sad (confidence: 0.89)
```

**Time**: 30-60 seconds

---

## Running the Chatbot

### GUI Interface (Recommended for Demo)
```bash
python main.py --interface gui
```

**Features**:
- Modern, clean interface
- Real-time conversation
- Visual diagnosis information
- Easy to navigate
- Professional appearance

### CLI Interface (Recommended for Development)
```bash
python main.py --interface cli
```

**Features**:
- Fast and responsive
- Terminal-based
- Easy command structure
- Detailed output formatting
- Conversation history

### Default Interface
```bash
python main.py
# Defaults to GUI
```

---

## Using the CLI Interface

### Starting the CLI
```bash
python main.py --interface cli
```

### Commands

| Command | Description |
|---------|-------------|
| `quit` or `exit` | End the conversation |
| `help` | Show help information |
| `history` | Display conversation history |
| `clear` | Clear the screen |

### Example Conversation
```
You: Hello, I need help
Bot: Hello! I'm here to support you. How are you feeling today?

You: I'm feeling really sad and I can't sleep at night
Bot: I'm sorry you're feeling this way. Can you tell me more...

[Intent: feeling_sad, Confidence: 0.89]
Detected symptoms: persistent sadness, sleep disturbances

Possible Condition: Major Depressive Disorder
Confidence: 75%
Severity: Moderate

Suggested Treatments:
  • Cognitive Behavioral Therapy (CBT)
  • Antidepressant medication
  • Exercise and physical activity

You: Thank you
Bot: You're welcome! I'm here to support you anytime.

You: exit
Bot: Take care! Remember to reach out to a healthcare
     professional if you need support.
```

### Tips for CLI
- Type naturally as you would speak
- Use complete sentences for best results
- Review history to see your conversation pattern
- Use clear command to reset and start fresh

---

## Using the GUI Interface

### Starting the GUI
```bash
python main.py --interface gui
```

### Interface Components

1. **Header**: Title and branding
2. **Chat Display**: Conversation history
3. **Input Box**: Type your messages (multi-line)
4. **Send Button**: Submit your message
5. **Clear Button**: Clear conversation history
6. **Help Button**: Show help information
7. **Disclaimer**: Safety notice

### Keyboard Shortcuts

- **Enter**: Send message
- **Shift+Enter**: New line (multi-line input)

### Color Coding

- **Blue**: Your messages
- **Green**: Bot messages
- **Red**: Diagnosis information
- **Gray**: System information

### Example Usage

1. **Start**: GUI opens with welcome message
2. **Type**: Enter your message in the input box
3. **Send**: Click "Send" or press Enter
4. **View**: See response with diagnosis (if applicable)
5. **Continue**: Keep conversing
6. **Help**: Click "Help" for information
7. **Clear**: Click "Clear Chat" to reset

### GUI Tips
- Use Shift+Enter for multi-line messages
- Scroll up to review conversation
- Diagnosis info appears in formatted boxes
- Close window to exit

---

## Running the Demo

### Interactive Demo
```bash
python demo.py
```

**What it shows**:
1. Basic interaction (greetings, thanks)
2. Symptom detection from text
3. Mental health diagnosis
4. Crisis detection and handling
5. Knowledge graph analysis
6. Multi-agent system collaboration
7. System statistics

**Duration**: 5-10 minutes

### Demo Features
- Step-by-step walkthrough
- Pause between sections (Press Enter to continue)
- Real system output
- Explanation of each component

---

## Evaluation

### Running Evaluation
```bash
cd evaluation
python evaluate.py
```

**What it evaluates**:
1. **Intent Classification**: Accuracy, precision, recall
2. **Symptom Extraction**: Precision, recall, F1-score
3. **Response Quality**: Length, appropriateness

**Output**:
- Console: Detailed results per test
- File: `evaluation_report.json`

### Understanding Results

```
INTENT CLASSIFICATION EVALUATION
==========================================
✓ Test 1/7
  Input: I'm feeling really sad and can't sleep
  Expected: feeling_sad
  Predicted: feeling_sad

Intent Classification Accuracy: 85.71% (6/7)
```

### Metrics

| Metric | Good | Excellent |
|--------|------|-----------|
| Accuracy | >70% | >85% |
| Precision | >0.7 | >0.85 |
| Recall | >0.7 | >0.85 |
| F1-Score | >0.7 | >0.85 |

---

## Customization

### Adding New Conditions

Edit `data/knowledge_base.json`:

```json
{
  "id": "new_condition",
  "name": "New Condition Name",
  "category": "category_type",
  "symptoms": ["symptom1", "symptom2"],
  "severity_levels": ["mild", "moderate", "severe"],
  "treatments": ["treatment1", "treatment2"],
  "description": "Description of the condition"
}
```

**Then retrain**: `python src/ml_models/train.py`

### Adding New Intents

Edit `data/intents.json`:

```json
{
  "tag": "new_intent",
  "patterns": [
    "example pattern 1",
    "example pattern 2"
  ],
  "responses": [
    "response 1",
    "response 2"
  ]
}
```

**Then retrain**: `python src/ml_models/train.py`

### Modifying Responses

1. Open `data/intents.json`
2. Find the intent tag
3. Edit the `responses` array
4. No retraining needed for response changes

### Adjusting Confidence Thresholds

Edit `src/ml_models/diagnostic_system.py`:

```python
# Severity determination
if match_ratio >= 0.7:  # Change threshold
    return 'severe'
```

---

## Troubleshooting

### Common Issues

#### Issue: Module not found
```
ModuleNotFoundError: No module named 'nltk'
```
**Solution**:
```bash
pip install -r requirements.txt
```

#### Issue: NLTK data not found
```
LookupError: Resource punkt not found
```
**Solution**:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

#### Issue: Model file not found
```
FileNotFoundError: models/intent_classifier.pkl
```
**Solution**:
```bash
python src/ml_models/train.py
```

#### Issue: Tkinter not available (GUI)
```
ModuleNotFoundError: No module named '_tkinter'
```
**Solution**:
- **Linux**: `sudo apt-get install python3-tk`
- **Windows**: Reinstall Python with Tkinter option
- **Mac**: Should be pre-installed
- **Alternative**: Use CLI interface

#### Issue: Low accuracy
**Solution**:
- Add more training examples to `data/intents.json`
- Retrain the model
- Check for typos in patterns

#### Issue: Slow performance
**Solution**:
- Close other applications
- Use CLI instead of GUI
- Check system resources

---

## Advanced Usage

### Python API

```python
from main import initialize_system

# Initialize
coordinator = initialize_system()

# Process input
result = coordinator.process("I'm feeling sad")

# Get results
print(result['intent'])
print(result['symptoms'])
print(result['diagnosis'])
print(result['response'])
```

### Custom Interface

```python
from src.agents.coordinator_agent import CoordinatorAgent
from src.interface.cli_interface import CLIInterface

coordinator = CoordinatorAgent()
# ... register agents ...

# Create your custom interface
class MyInterface:
    def __init__(self, coordinator):
        self.coordinator = coordinator
    
    def run(self):
        # Your custom logic
        pass
```

---

## File Structure Reference

```
Mental-Health-Chatbot-FYP/
├── main.py                  # Main entry point
├── demo.py                  # Interactive demo
├── requirements.txt         # Dependencies
├── README.md               # Project overview
├── QUICKSTART.md           # Quick start guide
├── USAGE_GUIDE.md          # This file
│
├── data/                   # Data files
│   ├── knowledge_base.json # Conditions, symptoms, treatments
│   ├── intents.json        # Intent patterns and responses
│   └── preprocessed/       # Processed data (auto-generated)
│
├── src/                    # Source code
│   ├── agents/            # Agent system
│   ├── nlp/               # NLP processing
│   ├── knowledge/         # Knowledge base
│   ├── planning/          # Graph search
│   ├── ml_models/         # ML models
│   └── interface/         # UI components
│
├── models/                # Trained models
│   └── intent_classifier.pkl
│
├── evaluation/            # Evaluation scripts
│   ├── evaluate.py
│   └── evaluation_report.json
│
└── docs/                  # Documentation
    ├── PROPOSAL.md
    ├── SYSTEM_DESIGN.md
    ├── FINAL_REPORT.md
    └── PRESENTATION_OUTLINE.md
```

---

## Best Practices

### For Testing
1. Start with CLI for faster testing
2. Test each intent separately
3. Try edge cases
4. Check crisis handling

### For Demo
1. Use GUI for visual appeal
2. Prepare conversation flow
3. Have backup examples ready
4. Explain what's happening

### For Development
1. Use virtual environment
2. Test after each change
3. Retrain after data changes
4. Document your modifications

---

## Getting Help

### Documentation
- `README.md`: Project overview
- `QUICKSTART.md`: 5-minute start
- `docs/SYSTEM_DESIGN.md`: Architecture details
- `docs/FINAL_REPORT.md`: Complete report

### Code Documentation
- Check inline comments
- Review function docstrings
- See module-level documentation

### Debugging
```bash
# Enable verbose output
python main.py --interface cli --verbose

# Check logs (if logging is enabled)
tail -f logs/chatbot.log
```

---

## Performance Optimization

### Speed
- Use CLI for faster interaction
- Close unnecessary applications
- Ensure model is pre-trained

### Accuracy
- Add more training examples
- Expand knowledge base
- Fine-tune confidence thresholds

### Memory
- Clear conversation history regularly
- Restart application periodically
- Monitor system resources

---

**Need more help? Check the documentation in the `docs/` folder!**

