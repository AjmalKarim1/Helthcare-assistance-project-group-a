"""
Text Preprocessing Module
Uses NLTK for text cleaning and preprocessing
"""

import re
import string
import nltk
from typing import List, Set
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer


class TextPreprocessor:
    """
    Preprocesses text using NLTK
    """
    
    def __init__(self):
        """Initialize preprocessor and download required NLTK data"""
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Keep some important words for mental health context
        important_words = {
            'not', 'no', 'never', 'nothing', 'nowhere', 'neither',
            'nobody', 'none', 'very', 'too', 'down', 'up'
        }
        self.stop_words = self.stop_words - important_words
    
    def clean_text(self, text: str) -> str:
        """
        Clean text by removing special characters and extra spaces
        
        Args:
            text (str): Raw text
            
        Returns:
            str: Cleaned text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www.\S+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into words
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of tokens
        """
        return word_tokenize(text)
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """
        Remove stopwords from tokens
        
        Args:
            tokens (list): List of tokens
            
        Returns:
            list: Filtered tokens
        """
        return [token for token in tokens if token not in self.stop_words]
    
    def lemmatize(self, tokens: List[str]) -> List[str]:
        """
        Lemmatize tokens
        
        Args:
            tokens (list): List of tokens
            
        Returns:
            list: Lemmatized tokens
        """
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def remove_punctuation(self, tokens: List[str]) -> List[str]:
        """
        Remove punctuation from tokens
        
        Args:
            tokens (list): List of tokens
            
        Returns:
            list: Tokens without punctuation
        """
        return [token for token in tokens if token not in string.punctuation]
    
    def preprocess(self, text: str, remove_stop: bool = False) -> List[str]:
        """
        Complete preprocessing pipeline
        
        Args:
            text (str): Raw text
            remove_stop (bool): Whether to remove stopwords
            
        Returns:
            list: Preprocessed tokens
        """
        # Clean text
        text = self.clean_text(text)
        
        # Tokenize
        tokens = self.tokenize(text)
        
        # Remove punctuation
        tokens = self.remove_punctuation(tokens)
        
        # Remove stopwords (optional)
        if remove_stop:
            tokens = self.remove_stopwords(tokens)
        
        # Lemmatize
        tokens = self.lemmatize(tokens)
        
        return tokens
    
    def preprocess_text(self, text: str, join: bool = True) -> str:
        """
        Preprocess text and return as string
        
        Args:
            text (str): Raw text
            join (bool): Whether to join tokens back into string
            
        Returns:
            str: Preprocessed text
        """
        tokens = self.preprocess(text, remove_stop=False)
        return ' '.join(tokens) if join else tokens


def download_nltk_data():
    """
    Download required NLTK data
    """
    required_data = [
        'punkt',
        'stopwords',
        'wordnet',
        'averaged_perceptron_tagger',
        'maxent_ne_chunker',
        'words'
    ]
    
    for data in required_data:
        try:
            nltk.download(data, quiet=True)
        except Exception as e:
            print(f"Warning: Could not download {data}: {e}")


# Download NLTK data when module is imported
try:
    download_nltk_data()
except:
    pass

