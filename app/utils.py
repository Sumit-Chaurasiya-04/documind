import pdfplumber
import os

def extract_text_from_file(file_obj, file_type):
    """
    Extracts text from uploaded file objects (Streamlit uploads).
    """
    text = ""
    try:
        if file_type == "application/pdf":
            with pdfplumber.open(file_obj) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        elif file_type in ["text/plain", "text/markdown"]:
            text = file_obj.read().decode("utf-8")
        else:
            return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None
    
    return text.strip()