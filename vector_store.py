import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []

    def add(self, embeddings, documents):
        self.index.add(np.array(embeddings))
        self.texts.extend(documents)

    def search(self, embedding, top_k=3):
        D, I = self.index.search(np.array([embedding]), top_k)
        return [self.texts[i] for i in I[0] if i < len(self.texts)]
