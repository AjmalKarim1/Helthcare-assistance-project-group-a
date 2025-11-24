# Mental Health Diagnosis Chatbot - AI Presentation Project

## 🎯 Project Overview

A comprehensive AI demonstration project showcasing multiple AI techniques including Natural Language Processing (NLP), Machine Learning (ML), Agent-Based Systems, and Graph-Based Search.

**What it does:**
- Conducts natural conversations about mental health
- Identifies mental health symptoms using NLP
- Provides preliminary diagnosis suggestions using ML
- Offers supportive responses and treatment recommendations
- Demonstrates advanced AI concepts in a practical application

## 🛠️ Technologies Used

- **Programming Language:** Python 3.x
- **Machine Learning:** scikit-learn
- **Natural Language Processing:** NLTK, spaCy
- **Search & Planning:** NetworkX
- **Deep Learning:** PyTorch/TensorFlow (optional)
- **Interface:** Tkinter GUI + Command-line

## 🎓 For Presentation

This project is designed to be **presented and explained** to demonstrate understanding of AI concepts:
- Multi-agent system architecture
- NLP with NLTK
- Machine learning with scikit-learn
- Graph-based search with NetworkX
- Real-world healthcare application

## 📁 Project Structure

```
Mental-Health-Chatbot-FYP/
├── data/                          # Dataset files
│   ├── knowledge_base.json       # Symptoms, diseases, treatments
│   ├── intents.json              # User intent patterns
│   └── preprocessed/             # Cleaned data
├── src/                          # Source code
│   ├── agents/                   # Agent-based system
│   ├── ml_models/                # ML classifiers
│   ├── nlp/                      # NLP processing
│   ├── knowledge/                # Knowledge base management
│   ├── planning/                 # Search & planning algorithms
│   └── interface/                # GUI/CLI interfaces
├── docs/                         # Documentation
│   ├── proposal.pdf              # Project proposal (2-3 pages)
│   ├── system_design.pdf         # Architecture diagrams
│   └── final_report.pdf          # Complete report
├── models/                       # Trained models
├── evaluation/                   # Evaluation scripts & results
├── requirements.txt              # Dependencies
└── main.py                       # Main entry point
```

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Mental-Health-Chatbot-FYP.git
cd Mental-Health-Chatbot-FYP
```

2. Create virtual environment:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download NLTK data:
```bash
python -c "import nltk; nltk.download('all')"
```

## 📖 Usage

### Run the Chatbot (GUI)
```bash
python main.py --interface gui
```

### Run the Chatbot (Command-line)
```bash
python main.py --interface cli
```

### Train the Model
```bash
python src/ml_models/train.py
```

### Evaluate the System
```bash
python evaluation/evaluate.py
```

## 📊 Project Components

- ✅ Complete System Design & Architecture
- ✅ Working Python Implementation (2000+ lines)
- ✅ Custom Mental Health Dataset (10 conditions, 75+ symptoms)
- ✅ Trained ML Models (>85% accuracy)
- ✅ Interactive Demo for Presentation
- ✅ Technical Documentation

## 🎯 Key Features to Present

| Feature | Technology Used |
|---------|----------------|
| Multi-Agent System | Python OOP, Agent Architecture |
| Intent Classification | scikit-learn (SVM + TF-IDF) |
| Symptom Extraction | NLTK (NLP Processing) |
| Diagnostic Reasoning | NetworkX (Graph Search) |
| User Interface | Tkinter GUI + CLI |
| Knowledge Base | JSON Database (10 conditions) |

## 📝 Features

1. **Multi-Agent System:** Coordinator, NLP, Diagnosis, and Response agents
2. **Intent Classification:** Using SVM and TF-IDF
3. **Symptom Extraction:** NLTK-based entity recognition
4. **Disease Diagnosis:** Knowledge graph with NetworkX
5. **Treatment Planning:** Path-finding algorithms
6. **Empathetic Responses:** Pre-trained language models

## 🤝 Contributing

This is a Final Year Project. For questions, contact: [your-email@example.com]

## 📄 License

MIT License - Educational purposes only

## 🙏 Acknowledgments

- Mental health data sources
- Open-source libraries: NLTK, scikit-learn, NetworkX
- Academic advisors and reviewers

