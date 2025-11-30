import pandas as pd
import numpy as np
import faiss
import pickle
import os
from datetime import datetime

class DocuMindEngine:
    def __init__(self, index_path="documind.index", metadata_path="metadata.pkl"):
        self.index_path = index_path
        self.metadata_path = metadata_path
        self.dimension = 384  # Dimension for all-MiniLM-L6-v2
        self.documents = []   # List of dicts: {'id', 'content', 'filename', 'date'}
        self.index = None
        self.load_state()

    def load_state(self):
        """Loads FAISS index and metadata from disk if they exist."""
        if os.path.exists(self.index_path) and os.path.exists(self.metadata_path):
            self.index = faiss.read_index(self.index_path)
            with open(self.metadata_path, 'rb') as f:
                self.documents = pickle.load(f)
        else:
            self.index = faiss.IndexFlatL2(self.dimension)
            self.documents = []

    def save_state(self):
        """Saves current index and metadata to disk."""
        faiss.write_index(self.index, self.index_path)
        with open(self.metadata_path, 'wb') as f:
            pickle.dump(self.documents, f)

    def ingest_documents(self, docs_data, embedding_model):
        """
        docs_data: List of dicts {'content': str, 'filename': str}
        embedding_model: Instance of SemanticModel
        """
        if not docs_data:
            return 0

        texts = [d['content'] for d in docs_data]
        embeddings = embedding_model.encode(texts)
        
        # Convert to float32 for FAISS
        embeddings = np.array(embeddings).astype('float32')
        
        # Add to index
        self.index.add(embeddings)
        
        # Store metadata
        start_id = len(self.documents)
        for i, doc in enumerate(docs_data):
            self.documents.append({
                'id': start_id + i,
                'content': doc['content'],
                'filename': doc['filename'],
                'ingested_at': datetime.now().isoformat()
            })
        
        self.save_state()
        return len(docs_data)

    def search(self, query, embedding_model, k=5):
        """
        Returns top k matching documents.
        """
        if len(self.documents) == 0:
            return []

        query_vector = embedding_model.encode([query])
        query_vector = np.array(query_vector).astype('float32')
        
        distances, indices = self.index.search(query_vector, k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.documents) and idx != -1:
                doc = self.documents[idx]
                results.append({
                    'score': float(distances[0][i]), # L2 distance (lower is better)
                    'content': doc['content'],
                    'filename': doc['filename'],
                    'id': doc['id']
                })
        return results

    def get_all_docs(self):
        return pd.DataFrame(self.documents)