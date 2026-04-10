from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
client = MongoClient(os.getenv("MONGODB_URI"))
collection = client[os.getenv("MONGODB_DB")][os.getenv("MONGODB_VECTOR_COLLECTION")]

doc = collection.find_one({ "embedding": { "$exists": True } })

if doc:
    print("✅ Found doc with embedding:")
    print("🔹 Length:", len(doc["embedding"]))
    print("🔹 First 5 dims:", doc["embedding"][:5])
else:
    print("❌ No embedding field found!")
