import pytest
import os
import shutil
import numpy as np
from app.core import DocuMindEngine
from app.models import SemanticModel

# Mock the SemanticModel to avoid loading heavy weights during fast tests
class MockSemanticModel:
    def encode(self, text_list):
        # Return random vectors of correct dimension (384)
        return np.random.rand(len(text_list), 384).astype('float32')

@pytest.fixture
def test_engine():
    # Setup: Create temporary DB
    if os.path.exists("test_documind.index"):
        os.remove("test_documind.index")
    if os.path.exists("test_meta.pkl"):
        os.remove("test_meta.pkl")
        
    engine = DocuMindEngine("test_documind.index", "test_meta.pkl")
    yield engine
    
    # Teardown: Cleanup
    if os.path.exists("test_documind.index"):
        os.remove("test_documind.index")
    if os.path.exists("test_meta.pkl"):
        os.remove("test_meta.pkl")

def test_ingestion(test_engine):
    mock_model = MockSemanticModel()
    docs = [
        {'filename': 'test1.txt', 'content': 'Hello world'},
        {'filename': 'test2.txt', 'content': 'Data science is cool'}
    ]
    
    count = test_engine.ingest_documents(docs, mock_model)
    assert count == 2
    assert len(test_engine.documents) == 2

def test_search(test_engine):
    mock_model = MockSemanticModel()
    docs = [{'filename': 'res.txt', 'content': 'Result content'}]
    test_engine.ingest_documents(docs, mock_model)
    
    results = test_engine.search("query", mock_model, k=1)
    assert len(results) == 1
    assert results[0]['filename'] == 'res.txt'