from src.vector_search.a7_vector_search_final import query_vector_search

def get_search_results(query):
    """
    Returns the top 5 documents matching the query.
    """
    results = query_vector_search(query, 5)
    return results

if __name__ == "__main__":
    # For testing purposes
    query = input("Enter your legal query: ")
    results = get_search_results(query)
    for i, doc in enumerate(results, start=1):
        print(f"Result {i}: {doc}")