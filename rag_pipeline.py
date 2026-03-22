from loader import load_documents
from retriever import prepare_store, retrieve
from generator import generate

docs = load_documents()
store = prepare_store(docs)

def generate_answer(query):
    context = " ".join(retrieve(query, store))
    return generate(context, query)
