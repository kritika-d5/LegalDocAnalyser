# context_formatter.py
def format_context(docs):
    """
    Format the list of documents retrieved from vector search
    into a context string for LLM.
    """
    context = "\n\n".join([doc['summary'] for doc in docs])
    return context
