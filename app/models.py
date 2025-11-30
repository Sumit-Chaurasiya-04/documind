import streamlit as st
from sentence_transformers import SentenceTransformer
from transformers import pipeline
import torch

class SemanticModel:
    """
    Wrapper for the embedding model to ensure it loads once.
    Uses 'all-MiniLM-L6-v2': small (80MB), fast, decent accuracy.
    """
    def __init__(self):
        # Cache to disk to avoid re-downloading
        self.model_name = 'sentence-transformers/all-MiniLM-L6-v2'
        self.model = SentenceTransformer(self.model_name)

    def encode(self, text_list):
        return self.model.encode(text_list)

class Summarizer:
    """
    Wrapper for the summarization model.
    Uses 'google/flan-t5-small': ~300MB, runs on CPU.
    """
    def __init__(self):
        try:
            self.pipe = pipeline(
                "summarization", 
                model="google/flan-t5-small", 
                device=-1  # Force CPU
            )
        except Exception as e:
            print(f"Failed to load summarizer: {e}")
            self.pipe = None

    def summarize(self, text, max_length=100):
        if not self.pipe:
            return "Summarizer model not loaded (Check RAM)."
        
        # Simple truncation to fit model context
        input_text = text[:1024] 
        try:
            res = self.pipe(input_text, max_length=max_length, min_length=30, do_sample=False)
            return res[0]['summary_text']
        except Exception as e:
            return f"Error during summarization: {e}"

@st.cache_resource
def load_semantic_model():
    return SemanticModel()

@st.cache_resource
def load_summarizer():
    return Summarizer()