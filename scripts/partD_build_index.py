import json
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# Load policy corpus
with open("data/help_center.json", "r", encoding="utf-8") as f:
    policies = json.load(f)

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

ids = [doc["doc_id"] for doc in policies]

documents = [
    f'{doc["doc_id"]}: {doc["text"]}'
    for doc in policies
]

categories = [
    doc["doc_id"].split("-")[1]
    for doc in policies
]

embeddings = model.encode(
    documents,
    normalize_embeddings=True,
    convert_to_numpy=True
)

# Create persistent ChromaDB
Path("chroma_db").mkdir(exist_ok=True)

client = chromadb.PersistentClient(path="chroma_db")

# Recreate collection to ensure a clean rebuild
try:
    client.delete_collection("zomato_policies")
except Exception:
    pass

collection = client.create_collection(
    name="zomato_policies",
    configuration={"hnsw": {"space": "cosine"}}
)

collection.add(
    ids=ids,
    documents=documents,
    embeddings=embeddings.tolist(),
    metadatas=[
        {"category": category}
        for category in categories
    ]
)

print("Index rebuilt successfully.")
print("Collection count:", collection.count())
