from embedder import embed
from vector_store import VectorStore
from config import CHUNK_SIZE, TOP_K
import textwrap

def split_text(text, chunk_size):
    return textwrap.wrap(text, chunk_size)

def prepare_store(docs):
    store = VectorStore(dim=384)
    chunks = []
    for doc in docs:
        chunks.extend(split_text(doc, CHUNK_SIZE))
    embeddings = embed(chunks)
    store.add(embeddings, chunks)
    return store

def retrieve(query, store):
    query_embedding = embed([query])[0].cpu().numpy()
    return store.search(query_embedding, top_k=TOP_K)
