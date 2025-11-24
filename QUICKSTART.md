# Quick Start Guide for Presentation

## 🚀 Get Ready to Present in 5 Minutes

### Step 1: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

### Step 2: Train the Model (First Time Only)

```bash
python src/ml_models/train.py
```

This will:
- Load the intents data
- Train the intent classifier
- Save the model to `models/intent_classifier.pkl`
- Take about 30-60 seconds

### Step 3: Run the Chatbot

#### Option A: Graphical Interface (Recommended)
```bash
python main.py --interface gui
```

#### Option B: Command-Line Interface
```bash
python main.py --interface cli
```

### Step 4: Try These Examples

Once the chatbot is running, try:

1. **Basic Greeting**:
   - "Hello, I need help"

2. **Describe Symptoms**:
   - "I'm feeling really sad and I can't sleep"
   - "I'm constantly worried about everything"
   - "I'm having panic attacks"

3. **Ask for Help**:
   - "What's wrong with me?"
   - "How can I get better?"

4. **End Conversation**:
   - "Thank you"
   - "Goodbye"

## 📊 Run the Demo

See all features in action:

```bash
python demo.py
```

## 🧪 Evaluate the System

Run performance evaluation:

```bash
cd evaluation
python evaluate.py
```

## 🛠️ Troubleshooting

### Issue: Model not found
**Solution**: Run `python src/ml_models/train.py` first

### Issue: NLTK data missing
**Solution**: 
```python
import nltk
nltk.download('all')
```

### Issue: Import errors
**Solution**: Make sure you're in the project root directory

### Issue: Tkinter not found (GUI)
**Solution**: 
- Windows: Usually pre-installed
- Linux: `sudo apt-get install python3-tk`
- macOS: Usually pre-installed

## 📁 Project Structure

```
Mental-Health-Chatbot-FYP/
├── main.py              # Main entry point
├── demo.py              # Demo script
├── requirements.txt     # Dependencies
├── data/               # Knowledge base & intents
├── src/                # Source code
├── models/             # Trained models
├── evaluation/         # Evaluation scripts
└── docs/               # Documentation
```

## 💡 Tips

1. **For Development**: Use the CLI for faster testing
2. **For Demo**: Use the GUI for better presentation
3. **For Evaluation**: Run evaluation script to get metrics
4. **Read the Docs**: Check `docs/` folder for detailed information

## 🎯 Next Steps

1. ✅ Try the chatbot with different inputs
2. ✅ Review the evaluation results
3. ✅ Read the system design document
4. ✅ Customize the knowledge base
5. ✅ Extend with new intents

## 📞 Support

For issues or questions:
- Check `docs/FINAL_REPORT.md` for detailed information
- Review `docs/SYSTEM_DESIGN.md` for architecture details
- See code comments for implementation details

---

**Happy Chatting! 🧠💬**

