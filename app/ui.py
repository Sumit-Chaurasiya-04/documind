import sys
import os
# Add the project root to the python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import streamlit as st
import pandas as pd
from app.core import DocuMindEngine
from app.models import load_semantic_model, load_summarizer
from app.utils import extract_text_from_file

# Configuration
st.set_page_config(page_title="DocuMind", layout="wide", page_icon="🧠")

# Initialize Engine
if 'engine' not in st.session_state:
    st.session_state.engine = DocuMindEngine()

engine = st.session_state.engine
semantic_model = load_semantic_model()

# Sidebar
st.sidebar.title("🧠 DocuMind")
st.sidebar.info("Offline Semantic Search & Assistant")
mode = st.sidebar.radio("Navigation", ["Search", "Ingest", "Database"])

# --- SEARCH TAB ---
if mode == "Search":
    st.header("🔍 Semantic Search")
    query = st.text_input("Ask a question or describe a document:", placeholder="e.g., How do neural networks learn?")
    
    if query:
        with st.spinner("Searching vector space..."):
            results = engine.search(query, semantic_model, k=3)
        
        if not results:
            st.warning("No documents found. Go to 'Ingest' to add data.")
        else:
            for res in results:
                with st.expander(f"📄 {res['filename']} (Relevance Score: {res['score']:.2f})", expanded=True):
                    st.markdown(f"**Snippet:** ...{res['content'][:300]}...")
                    
                    # Summarization Action
                    if st.button("Summarize this", key=res['id']):
                        with st.spinner("Reading and summarizing..."):
                            summarizer = load_summarizer()
                            summary = summarizer.summarize(res['content'])
                            st.success(f"**AI Summary:** {summary}")
                    
                    st.text_area("Full Text", res['content'], height=150, key=f"text_{res['id']}")

# --- INGEST TAB ---
elif mode == "Ingest":
    st.header("📥 Ingest Documents")
    
    # 1. Drag & Drop
    uploaded_files = st.file_uploader("Upload PDF, TXT, or MD", accept_multiple_files=True)
    if st.button("Process Uploaded Files") and uploaded_files:
        docs_to_ingest = []
        progress_bar = st.progress(0)
        
        for i, file in enumerate(uploaded_files):
            text = extract_text_from_file(file, file.type)
            if text:
                docs_to_ingest.append({'filename': file.name, 'content': text})
            progress_bar.progress((i + 1) / len(uploaded_files))
            
        count = engine.ingest_documents(docs_to_ingest, semantic_model)
        st.success(f"Successfully indexed {count} documents!")

    st.divider()

    # 2. Sample Data Loader
    st.subheader("Or Load Sample Data")
    if st.button("Load Built-in Research Dataset"):
        try:
            df = pd.read_csv("data/sample/research_abstracts.csv")
            docs_to_ingest = df.to_dict('records') # Expects keys 'content', 'filename'
            with st.spinner(f"Indexing {len(docs_to_ingest)} rows..."):
                engine.ingest_documents(docs_to_ingest, semantic_model)
            st.success("Sample data indexed successfully!")
        except Exception as e:
            st.error(f"Could not load sample data: {e}")

# --- DATABASE TAB ---
elif mode == "Database":
    st.header("💾 Knowledge Base")
    df = engine.get_all_docs()
    if not df.empty:
        st.dataframe(df[['id', 'filename', 'ingested_at', 'content']])
        st.caption(f"Total Documents: {len(df)}")
    else:
        st.info("Database is empty.")