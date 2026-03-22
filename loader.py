import os

def load_documents():
    docs = []
    for filename in os.listdir("documents"):
        with open(os.path.join("documents", filename), "r", encoding="utf-8") as f:
            docs.append(f.read())
    return docs
