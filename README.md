# DocuMind: The Private Semantic Search Engine

**DocuMind** is an offline-first, privacy-focused document assistant. It indexes your local text files (PDF, TXT, MD) and allows you to ask questions based on meaning rather than exact keywords using local AI models.

## 🚀 Features
- **Semantic Search:** Finds documents by concept (e.g., "climate change" finds articles about "global warming").
- **Local AI:** Uses `sentence-transformers` and `FAISS` on your CPU. No data leaves your machine.
- **Summarization:** Integrated `Flan-T5` model to summarize search results.
- **Guided UI:** Accessible Streamlit interface suitable for non-technical users.
- **Export:** Export insights to Excel/Power BI.

---

## 🛠️ Quickstart (VS Code on Windows/Linux)

### 1. Prerequisites
- VS Code installed.
- Python 3.9+ installed.
- Git installed.

### 2. Setup
Open your terminal (VS Code: `Ctrl + ~`) and run:

```bash
# Clone the repository (if not already done)
# git clone [https://github.com/your-username/documind.git](https://github.com/your-username/documind.git)
# cd documind

# Create a virtual environment
python -m venv venv

# Activate it
# Windows (Command Prompt):
venv\Scripts\activate
# Windows (Git Bash/PowerShell) or Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Download necessary ML models (automating the cache warmup)
python -c "from app.models import SemanticModel, Summarizer; SemanticModel(); Summarizer()"