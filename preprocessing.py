import pandas as pd
import re
import nltk
from nltk.corpus import stopwords

# Download stopwords only once
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

def load_data(path):
    print("Loading dataset...")

    df = pd.read_csv(path)

    df = df.dropna()
    df = df.drop_duplicates()
    df['text'] = df['text'].apply(clean_text)
    df['content'] = df['title'] + " " + df['text']
    df = df.drop_duplicates(subset='text')

    X = df['content']  
    y = df['label']

    return X, y