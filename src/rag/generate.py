# rag_answer.py
from transformers import pipeline
from prompt_templates import get_rag_prompt

# Load a text generation model for legal tasks (you can use others too)
generator = pipeline("text-generation", model="google/flan-t5-large", max_length=512)

def generate_answer(query, context):
    prompt = get_rag_prompt(query, context)
    result = generator(prompt, max_new_tokens=300, do_sample=False)
    return result[0]["generated_text"]
