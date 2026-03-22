from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL

model = SentenceTransformer(EMBEDDING_MODEL)

def embed(texts):
    return model.encode(texts, convert_to_tensor=True)
