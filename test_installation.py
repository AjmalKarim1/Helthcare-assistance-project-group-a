"""
Installation Test Script
Verifies that all dependencies and components are properly installed
"""

import sys
import os

def print_header(text):
    """Print section header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_status(check_name, status, message=""):
    """Print check status"""
    symbol = "✓" if status else "✗"
    status_text = "PASS" if status else "FAIL"
    print(f"{symbol} {check_name:<40} [{status_text}]")
    if message:
        print(f"  → {message}")

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    required = (3, 8)
    
    if version >= required:
        print_status("Python Version", True, f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_status("Python Version", False, f"Python {version.major}.{version.minor} (need 3.8+)")
        return False

def check_module(module_name, import_name=None):
    """Check if a module is installed"""
    if import_name is None:
        import_name = module_name
    
    try:
        __import__(import_name)
        print_status(f"Module: {module_name}", True)
        return True
    except ImportError:
        print_status(f"Module: {module_name}", False, f"Install with: pip install {module_name}")
        return False

def check_nltk_data():
    """Check if NLTK data is downloaded"""
    try:
        import nltk
        
        required_data = ['punkt', 'stopwords', 'wordnet', 'averaged_perceptron_tagger']
        all_present = True
        missing = []
        
        for data_name in required_data:
            try:
                if data_name == 'punkt':
                    nltk.data.find('tokenizers/punkt')
                elif data_name == 'stopwords':
                    nltk.data.find('corpora/stopwords')
                elif data_name == 'wordnet':
                    nltk.data.find('corpora/wordnet')
                elif data_name == 'averaged_perceptron_tagger':
                    nltk.data.find('taggers/averaged_perceptron_tagger')
            except LookupError:
                all_present = False
                missing.append(data_name)
        
        if all_present:
            print_status("NLTK Data", True, "All required data present")
            return True
        else:
            print_status("NLTK Data", False, f"Missing: {', '.join(missing)}")
            return False
    except:
        print_status("NLTK Data", False, "NLTK not installed")
        return False

def check_file_structure():
    """Check if required files and directories exist"""
    required_items = [
        ('data', True),
        ('data/knowledge_base.json', False),
        ('data/intents.json', False),
        ('src', True),
        ('src/agents', True),
        ('src/nlp', True),
        ('src/knowledge', True),
        ('src/planning', True),
        ('src/ml_models', True),
        ('src/interface', True),
        ('models', True),
        ('evaluation', True),
        ('docs', True),
        ('main.py', False),
        ('requirements.txt', False)
    ]
    
    all_present = True
    
    for item, is_dir in required_items:
        if is_dir:
            exists = os.path.isdir(item)
        else:
            exists = os.path.isfile(item)
        
        if exists:
            print_status(f"{'Dir' if is_dir else 'File'}: {item}", True)
        else:
            print_status(f"{'Dir' if is_dir else 'File'}: {item}", False, "Missing")
            all_present = False
    
    return all_present

def check_model():
    """Check if trained model exists"""
    model_path = os.path.join('models', 'intent_classifier.pkl')
    if os.path.exists(model_path):
        print_status("Trained Model", True, "models/intent_classifier.pkl found")
        return True
    else:
        print_status("Trained Model", False, "Run: python src/ml_models/train.py")
        return False

def check_gui_support():
    """Check if GUI (Tkinter) is available"""
    try:
        import tkinter
        print_status("GUI Support (Tkinter)", True)
        return True
    except ImportError:
        print_status("GUI Support (Tkinter)", False, "Install python3-tk")
        return False

def main():
    """Main test function"""
    print("\n" + "=" * 60)
    print("  MENTAL HEALTH CHATBOT - INSTALLATION TEST")
    print("=" * 60)
    
    results = []
    
    # Python version
    print_header("Python Environment")
    results.append(check_python_version())
    
    # Core dependencies
    print_header("Core Dependencies")
    results.append(check_module("numpy"))
    results.append(check_module("pandas"))
    results.append(check_module("scikit-learn", "sklearn"))
    results.append(check_module("nltk"))
    results.append(check_module("networkx"))
    
    # Optional dependencies
    print_header("Optional Dependencies")
    results.append(check_module("matplotlib"))
    results.append(check_module("plotly"))
    
    # NLTK data
    print_header("NLTK Data")
    results.append(check_nltk_data())
    
    # File structure
    print_header("Project Structure")
    results.append(check_file_structure())
    
    # Trained model
    print_header("Trained Models")
    results.append(check_model())
    
    # GUI support
    print_header("Interface Support")
    results.append(check_gui_support())
    
    # Summary
    print_header("Summary")
    passed = sum(results)
    total = len(results)
    percentage = (passed / total) * 100
    
    print(f"\nTests Passed: {passed}/{total} ({percentage:.1f}%)")
    
    if passed == total:
        print("\n🎉 All checks passed! Your installation is complete.")
        print("\nNext steps:")
        print("  1. If model is not trained: python src/ml_models/train.py")
        print("  2. Run the chatbot: python main.py")
        print("  3. Try the demo: python demo.py")
    else:
        print("\n⚠️  Some checks failed. Please review the failures above.")
        print("\nCommon fixes:")
        print("  • Install dependencies: pip install -r requirements.txt")
        print("  • Download NLTK data: python -c \"import nltk; nltk.download('all')\"")
        print("  • Train model: python src/ml_models/train.py")
    
    print("\n" + "=" * 60)
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

