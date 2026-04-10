import os
from dotenv import load_dotenv
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer

# Load environment variables
load_dotenv()

# MongoDB Config
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("MONGODB_DB", "legal-documents")
COLLECTION_NAME = os.getenv("MONGODB_VECTOR_COLLECTION", "embedded-cluster")

# Vector Search Index name
VECTOR_INDEX_NAME = os.getenv("MONGODB_VECTOR_INDEX", "vector-search-1")

# Connect to MongoDB
client = MongoClient(MONGODB_URI)
collection = client[DB_NAME][COLLECTION_NAME]

print("Connected to:", os.getenv("MONGODB_URI"))

# Load embedding model once
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
def query_vector_search(query_text: str, limit: int = 5):
    query_vector = model.encode(query_text).tolist()

    pipeline = [
        {
            "$vectorSearch": {
                "index": VECTOR_INDEX_NAME,
                "path": "embedding",
                "queryVector": query_vector,
                "numCandidates": 200,
                "limit": limit,
                "similarity": "cosine"
            }
        },
        {
            "$project": {
                "_id": 1,
                "summary": 1,
                "document": 1,
                "case_type": 1,
                "location": 1,
                "court": 1,
                "year": 1,
                "score": {"$meta": "vectorSearchScore"}
            }
        }
    ]

    results = list(collection.aggregate(pipeline))
    print(f"\nMongoDB returned {len(results)} result(s).")

    for i, doc in enumerate(results):
        print(f"Result {i+1}: Score = {round(doc['score'], 4)}")
        print(f"   Summary = {doc['summary'][:100]}...\n")

    if results:
        print(results[0])  # or use pprint for formatting

    return [
    {
        "id": str(doc["_id"]),
        "summary": doc.get("summary", ""),
        "document": doc.get("document", ""),
        "case_type": doc.get("case_type", []),
        "location": doc.get("location", "Unknown"),
        "court": doc.get("court", "Unknown"),
        "year": doc.get("year", "Year N/A"),
        "score": round(doc["score"], 4)
    } for doc in results
]


