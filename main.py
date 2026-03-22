from fastapi import FastAPI, Query
from rag_pipeline import generate_answer

app = FastAPI()

@app.get("/rag")
def rag_query(question: str = Query(..., min_length=5)):
    answer = generate_answer(question)
    return {"question": question, "answer": answer}
