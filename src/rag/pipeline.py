from src.vector_search.a7_vector_search_final import query_vector_search
from src.rag.context_formatter import format_context
from src.rag.generate import generate_answer

def rag_pipeline(query: str) -> str:
    """
    End-to-End RAG pipeline:
    1. Retrieval: Get relevant documents via vector search.
    2. Augmentation: Combine retrieved docs to form a prompt.
    3. Generation: Generate an answer using an LLM.
    """
    # Retrieval
    retrieved_docs = query_vector_search(query, top_k=5)
    # Augmentation: build context prompt from retrieved summaries (or documents)
    context = format_context(retrieved_docs)
    # Generation: generate final answer from the prompt
    answer = generate_answer(query, context)
    return answer

if __name__ == "__main__":
    user_query = input("Enter your legal query: ")
    final_answer = rag_pipeline(user_query)
    print("\n🧠 Final Answer:\n", final_answer)