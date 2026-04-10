# prompt_templates.py
def get_rag_prompt(query, context):
    return f"""
You are a legal assistant. Use the following retrieved case context to answer the query.
Context:
{context}

Question: {query}
Answer:"""
