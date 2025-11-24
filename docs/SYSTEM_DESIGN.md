# System Design Document: Mental Health Diagnosis Chatbot

## 1. System Overview

The Mental Health Diagnosis Chatbot is an AI-powered system that uses a multi-agent architecture to provide mental health support, symptom analysis, and preliminary diagnosis suggestions.

### Key Features
- Natural language conversation interface
- Intent classification using machine learning
- Symptom extraction from user input
- Diagnosis based on symptom matching
- Treatment recommendations using graph search
- Both CLI and GUI interfaces
- Crisis intervention awareness

## 2. System Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE LAYER                     │
│  ┌──────────────────────┐    ┌───────────────────────────┐ │
│  │   CLI Interface      │    │    GUI Interface          │ │
│  │   (Command-line)     │    │    (Tkinter)             │ │
│  └──────────────────────┘    └───────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    AGENT COORDINATION LAYER                  │
│  ┌─────────────────────────────────────────────────────┐   │
│  │            Coordinator Agent                        │   │
│  │  - Manages agent communication                      │   │
│  │  - Maintains conversation state                     │   │
│  │  - Orchestrates processing pipeline                 │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
          ↓                    ↓                    ↓
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   NLP AGENT      │  │ DIAGNOSIS AGENT  │  │ RESPONSE AGENT   │
│                  │  │                  │  │                  │
│ • Intent Class.  │  │ • Symptom Match  │  │ • Context-aware  │
│ • Symptom Extr.  │  │ • Condition ID   │  │ • Empathetic     │
│ • Text Process   │  │ • Treatment Plan │  │ • Crisis Handle  │
└──────────────────┘  └──────────────────┘  └──────────────────┘
          ↓                    ↓                    ↓
┌─────────────────────────────────────────────────────────────┐
│                      CORE SERVICES LAYER                     │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐  │
│  │   NLP        │  │  Knowledge   │  │   Diagnostic    │  │
│  │  Processing  │  │     Base     │  │     System      │  │
│  │              │  │              │  │                 │  │
│  │ • Preproc.   │  │ • Conditions │  │ • ML Models     │  │
│  │ • Feature Ext│  │ • Symptoms   │  │ • Rule-based    │  │
│  │ • ML Models  │  │ • Treatments │  │ • Confidence    │  │
│  └──────────────┘  └──────────────┘  └─────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│               PLANNING & SEARCH LAYER                        │
│  ┌──────────────────────────────────────────────────────┐  │
│  │        Diagnostic Planner (NetworkX)                 │  │
│  │  • Knowledge Graph                                   │  │
│  │  • Symptom → Condition → Treatment paths            │  │
│  │  • Graph search algorithms                           │  │
│  │  • Centrality analysis                               │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                       DATA LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────────┐  │
│  │  Knowledge   │  │   Intents    │  │  Trained        │  │
│  │  Base JSON   │  │    JSON      │  │   Models        │  │
│  └──────────────┘  └──────────────┘  └─────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Agent Architecture

#### Coordinator Agent
- **Role**: Central orchestrator
- **Responsibilities**:
  - Receive user input from interface
  - Route data to appropriate specialized agents
  - Maintain conversation history
  - Compile results from all agents
  - Return integrated response

#### NLP Agent
- **Role**: Natural language understanding
- **Components**:
  - Intent Classifier (SVM + TF-IDF)
  - Symptom Extractor (Pattern matching + NER)
  - Text Preprocessor (NLTK)
- **Input**: Raw user text
- **Output**: Intent, symptoms, confidence score

#### Diagnosis Agent
- **Role**: Medical condition analysis
- **Components**:
  - Knowledge Base interface
  - Diagnostic System
  - Symptom history tracker
- **Input**: Symptoms, intent
- **Output**: Condition, treatments, confidence, severity

#### Response Agent
- **Role**: Response generation
- **Components**:
  - Intent-based response selector
  - Context formatter
  - Diagnosis information integrator
- **Input**: Intent, diagnosis, context
- **Output**: Empathetic, contextual response

## 3. Data Flow

### 3.1 Processing Pipeline

```
User Input
    ↓
[1] Text Preprocessing (NLTK)
    • Tokenization
    • Lemmatization
    • Stopword removal
    ↓
[2] Intent Classification (SVM)
    • TF-IDF vectorization
    • SVM prediction
    • Confidence scoring
    ↓
[3] Symptom Extraction
    • Pattern matching
    • Keyword detection
    • Knowledge base lookup
    ↓
[4] Diagnosis
    • Symptom-to-condition mapping
    • Graph-based reasoning
    • Confidence calculation
    ↓
[5] Treatment Planning (NetworkX)
    • Graph traversal
    • Path finding
    • Treatment prioritization
    ↓
[6] Response Generation
    • Template selection
    • Context integration
    • Empathy injection
    ↓
Display to User
```

## 4. Knowledge Representation

### 4.1 Knowledge Graph Structure

```
Symptoms (Blue nodes)
    ↓ (edges with weight=1.0)
Conditions (Red nodes)
    ↓ (edges with weight=1.0)
Treatments (Green nodes)

Example:
"persistent sadness" → "Depression" → "Cognitive Behavioral Therapy"
"excessive worry" → "Anxiety" → "Relaxation techniques"
```

### 4.2 Knowledge Base Schema

```json
{
  "mental_health_conditions": [
    {
      "id": "condition_id",
      "name": "Condition Name",
      "category": "disorder_type",
      "symptoms": ["symptom1", "symptom2"],
      "severity_levels": ["mild", "moderate", "severe"],
      "treatments": ["treatment1", "treatment2"],
      "description": "Description text"
    }
  ]
}
```

## 5. Algorithms Used

### 5.1 Machine Learning

**Intent Classification (SVM)**
```
Algorithm: Support Vector Machine with Linear Kernel
Features: TF-IDF (max_features=1000, ngram_range=(1,2))
Training: Supervised learning on intent patterns
Prediction: argmax(P(intent|text))
```

**Performance Metrics**:
- Accuracy
- Precision per class
- Recall per class
- F1-score

### 5.2 Search & Planning (NetworkX)

**Diagnostic Pathfinding**
```python
Algorithm: Shortest Path (Dijkstra's)
Input: Symptom nodes
Output: Path to condition nodes
Application: Find diagnostic reasoning path
```

**Treatment Planning**
```python
Algorithm: Graph Traversal (BFS)
Input: Condition node
Output: Connected treatment nodes
Application: Recommend treatments
```

**Symptom Importance**
```python
Algorithm: Degree Centrality
Metric: centrality(node) = degree(node) / (n-1)
Application: Identify key symptoms
```

### 5.3 NLP Processing

**Text Preprocessing**
```
1. Lowercase conversion
2. Tokenization (word_tokenize)
3. Punctuation removal
4. Lemmatization (WordNetLemmatizer)
5. Optional stopword removal
```

**Symptom Extraction**
```
Method 1: Regex pattern matching
Method 2: Keyword-to-symptom mapping
Method 3: Knowledge base lookup
Result: Union of all detected symptoms
```

## 6. Component Specifications

### 6.1 NLP Module

| Component | Technology | Purpose |
|-----------|------------|---------|
| Preprocessor | NLTK | Text cleaning and normalization |
| Intent Classifier | scikit-learn SVM | Classify user intent |
| Symptom Extractor | Regex + Dict | Extract symptoms from text |
| Vectorizer | TF-IDF | Convert text to features |

### 6.2 Knowledge Module

| Component | Technology | Purpose |
|-----------|------------|---------|
| Knowledge Base | JSON + Python | Store conditions/symptoms |
| Symptom Index | Dictionary | Fast symptom lookup |
| Condition Matcher | Python Logic | Match symptoms to conditions |

### 6.3 Planning Module

| Component | Technology | Purpose |
|-----------|------------|---------|
| Knowledge Graph | NetworkX DiGraph | Represent relationships |
| Path Finder | NetworkX | Find diagnostic paths |
| Centrality Analyzer | NetworkX | Analyze importance |

### 6.4 Interface Module

| Component | Technology | Purpose |
|-----------|------------|---------|
| CLI | Python input/print | Command-line interaction |
| GUI | Tkinter | Graphical interface |
| Message Formatter | Python | Format responses |

## 7. Evaluation Metrics

### 7.1 Intent Classification
- **Accuracy**: Overall correctness
- **Confusion Matrix**: Per-class performance
- **Confidence Scores**: Prediction certainty

### 7.2 Symptom Extraction
- **Precision**: Correct detections / Total detections
- **Recall**: Correct detections / Actual symptoms
- **F1-Score**: Harmonic mean of precision & recall

### 7.3 Diagnosis Quality
- **Match Percentage**: Symptoms matched / Total symptoms
- **Confidence Score**: Based on symptom coverage
- **Severity Accuracy**: Correct severity assessment

### 7.4 User Experience
- **Response Time**: Time to generate response
- **Response Quality**: Appropriateness and empathy
- **Crisis Handling**: Proper detection and guidance

## 8. Security & Privacy

### 8.1 Data Protection
- No storage of personal health information
- Conversation history kept in memory only
- No network transmission of user data

### 8.2 Safety Features
- Crisis detection (suicide keywords)
- Immediate crisis resource display
- Clear disclaimers about not being medical advice
- Encouragement to seek professional help

## 9. Scalability Considerations

### 9.1 Knowledge Base Expansion
- Easy addition of new conditions
- Symptom dictionary can be extended
- Treatment options can be updated

### 9.2 Model Improvement
- Retrain intent classifier with more data
- Fine-tune confidence thresholds
- Add more intent categories

### 9.3 Feature Additions
- Multi-language support
- Voice interface
- Integration with telemedicine platforms
- Personalized user profiles (optional)

## 10. Technology Stack Summary

| Layer | Technologies |
|-------|--------------|
| Frontend | Tkinter, CLI (Python) |
| Agent System | Python Classes, OOP |
| NLP | NLTK, scikit-learn |
| ML Models | SVM, TF-IDF |
| Graph Processing | NetworkX |
| Data Storage | JSON files |
| Evaluation | Python, matplotlib |

## 11. Deployment

### 11.1 System Requirements
- Python 3.8+
- 4GB RAM minimum
- 500MB disk space
- Operating System: Windows, Linux, macOS

### 11.2 Installation Steps
1. Clone repository
2. Create virtual environment
3. Install dependencies (requirements.txt)
4. Download NLTK data
5. Train models (if needed)
6. Run main.py

## 12. Conclusion

This system design provides a modular, extensible architecture for mental health diagnosis and support. The multi-agent approach ensures separation of concerns, while the knowledge graph enables sophisticated reasoning about symptoms, conditions, and treatments.

---

**Document Version**: 1.0  
**Last Updated**: [Current Date]  
**Project**: Mental Health Diagnosis Chatbot FYP

