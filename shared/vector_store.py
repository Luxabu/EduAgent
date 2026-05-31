# shared/vector_store.py
import os
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from .config import Config

class VectorStore:
    def __init__(self):
        os.makedirs(Config.VECTOR_DB_PATH, exist_ok=True)
        
        # Dùng model embedding nhẹ
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        
        self.dimension = 384
        self.index_path = os.path.join(Config.VECTOR_DB_PATH, "faiss.index")
        
        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)
            self.documents = self._load_documents()
        else:
            self.index = faiss.IndexFlatL2(self.dimension)
            self.documents = []
    
    def _load_documents(self):
        doc_path = os.path.join(Config.VECTOR_DB_PATH, "documents.npy")
        if os.path.exists(doc_path):
            return np.load(doc_path, allow_pickle=True).tolist()
        return []
    
    def _save_documents(self):
        doc_path = os.path.join(Config.VECTOR_DB_PATH, "documents.npy")
        np.save(doc_path, np.array(self.documents))
    
    def add_documents(self, texts: list):
        if not texts:
            return
        
        embeddings = self.encoder.encode(texts)
        self.index.add(np.array(embeddings).astype('float32'))
        self.documents.extend(texts)
        
        faiss.write_index(self.index, self.index_path)
        self._save_documents()
    
    def search(self, query: str, k: int = 3):
        if self.index.ntotal == 0:
            return []
        
        query_embedding = self.encoder.encode([query])
        distances, indices = self.index.search(np.array(query_embedding).astype('float32'), k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1 and idx < len(self.documents):
                results.append({
                    "content": self.documents[idx],
                    "score": float(distances[0][i])
                })
        return results