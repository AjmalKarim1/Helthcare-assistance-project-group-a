@echo off
REM Mental Health Chatbot - Quick Launch Script for Windows
REM This script provides an easy way to run the chatbot

echo =========================================================
echo   Mental Health Chatbot - Quick Launch
echo =========================================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found. Setting up...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing dependencies...
    pip install -r requirements.txt
    python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
) else (
    call venv\Scripts\activate.bat
)

REM Check if model is trained
if not exist "models\intent_classifier.pkl" (
    echo Model not found. Training...
    python src\ml_models\train.py
)

echo.
echo =========================================================
echo   Choose Interface:
echo =========================================================
echo   1. GUI (Graphical Interface) - Recommended
echo   2. CLI (Command-line Interface)
echo   3. Run Demo
echo   4. Run Evaluation
echo   5. Test Installation
echo   6. Exit
echo =========================================================
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" (
    echo.
    echo Launching GUI...
    python main.py --interface gui
) else if "%choice%"=="2" (
    echo.
    echo Launching CLI...
    python main.py --interface cli
) else if "%choice%"=="3" (
    echo.
    echo Running Demo...
    python demo.py
) else if "%choice%"=="4" (
    echo.
    echo Running Evaluation...
    cd evaluation
    python evaluate.py
    cd ..
) else if "%choice%"=="5" (
    echo.
    echo Testing Installation...
    python test_installation.py
) else if "%choice%"=="6" (
    echo.
    echo Goodbye!
    exit /b
) else (
    echo.
    echo Invalid choice. Please run the script again.
)

echo.
echo =========================================================
echo   Press any key to exit...
echo =========================================================
pause > nul

