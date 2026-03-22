from transformers import pipeline
from config import GENERATION_MODEL

generator = pipeline("text-generation", model=GENERATION_MODEL)

def generate(context, question):
    prompt = f"Context: {context}\nQuestion: {question}\nAnswer:"
    result = generator(prompt, max_new_tokens=50, do_sample=True)
    return result[0]['generated_text'].split("Answer:")[-1].strip()
