#!/bin/bash
# Mental Health Chatbot - Quick Launch Script for Linux/Mac
# This script provides an easy way to run the chatbot

echo "========================================================="
echo "  Mental Health Chatbot - Quick Launch"
echo "========================================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Setting up..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
    python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
else
    source venv/bin/activate
fi

# Check if model is trained
if [ ! -f "models/intent_classifier.pkl" ]; then
    echo "Model not found. Training..."
    python src/ml_models/train.py
fi

echo ""
echo "========================================================="
echo "  Choose Interface:"
echo "========================================================="
echo "  1. GUI (Graphical Interface) - Recommended"
echo "  2. CLI (Command-line Interface)"
echo "  3. Run Demo"
echo "  4. Run Evaluation"
echo "  5. Test Installation"
echo "  6. Exit"
echo "========================================================="
echo ""

read -p "Enter your choice (1-6): " choice

case $choice in
    1)
        echo ""
        echo "Launching GUI..."
        python main.py --interface gui
        ;;
    2)
        echo ""
        echo "Launching CLI..."
        python main.py --interface cli
        ;;
    3)
        echo ""
        echo "Running Demo..."
        python demo.py
        ;;
    4)
        echo ""
        echo "Running Evaluation..."
        cd evaluation
        python evaluate.py
        cd ..
        ;;
    5)
        echo ""
        echo "Testing Installation..."
        python test_installation.py
        ;;
    6)
        echo ""
        echo "Goodbye!"
        exit 0
        ;;
    *)
        echo ""
        echo "Invalid choice. Please run the script again."
        ;;
esac

echo ""
echo "========================================================="
echo "  Press Enter to exit..."
echo "========================================================="
read

