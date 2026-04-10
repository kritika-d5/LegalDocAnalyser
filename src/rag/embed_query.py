# embed_query.py
from sentence_transformers import SentenceTransformer

# Load a lightweight HF embedding model (adjust if needed)
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def embed_text(text: str):
    """Embed a single query or text chunk"""
    return model.encode(text, normalize_embeddings=True).tolist()
