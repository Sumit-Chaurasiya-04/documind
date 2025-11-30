# Architecture: DocuMind

## Component Boundaries

1.  **Frontend (Streamlit)**: 
    -   Handles user inputs, file uploads, and visualization.
    -   Stateless UI re-renders on interaction.
    -   Interacts with `Core Engine` for logic and `Models` for inference.

2.  **Core Engine (`app/core.py`)**:
    -   **Indexing**: Orchestrates ingestion. Converts text -> vector using Model -> stores in FAISS.
    -   **Storage**: 
        -   Vectors: `faiss.IndexFlatL2` (Disk: `.index`).
        -   Metadata: Python Dictionary serialized with `pickle` (Disk: `.pkl`).
    -   **Search**: Performs Nearest Neighbor search in FAISS.

3.  **Model Layer (`app/models.py`)**:
    -   Abstracts Hugging Face logic.
    -   **Embedding**: `sentence-transformers/all-MiniLM-L6-v2`.
    -   **Summarization**: `google/flan-t5-small`.
    -   Implements Singleton/Caching pattern to prevent memory spikes.

## Swapping Models
To swap models (e.g., to a stronger BERT model):
1.  Open `app/models.py`.
2.  Change `self.model_name` in `SemanticModel`.
3.  **Important**: You must delete existing `.index` files and re-ingest data, as vector dimensions might change (e.g., 384 -> 768).