"""
preprocess.py
-------------
Handles text preprocessing such as:
- lowercasing
- punctuation removal
- stopword removal
"""
import string
from nltk.corpus import stopwords

def preprocess_text(text):
    """
    Cleans the input text for NLP processing.
    """

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Remove stopwords
    stop_words = set(stopwords.words("english"))
    words = text.split()
    filtered_words = [word for word in words if word not in stop_words]

    return " ".join(filtered_words)
