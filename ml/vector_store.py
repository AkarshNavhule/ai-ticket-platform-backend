import faiss
import numpy as np
import pickle
import os
from ml.embeddings import generate_embedding

dimension = 384
INDEX_FILE = "faiss_index.bin"
TEXTS_FILE = "ticket_texts.pkl"

# Load existing index or create a new one
if os.path.exists(INDEX_FILE) and os.path.exists(TEXTS_FILE):
    index = faiss.read_index(INDEX_FILE)
    with open(TEXTS_FILE, "rb") as f:
        ticket_texts = pickle.load(f)
else:
    index = faiss.IndexFlatL2(dimension)
    ticket_texts = []


def add_ticket_to_vector_store(ticket_text: str):
    embedding = generate_embedding(ticket_text)
    embedding = np.array([embedding]).astype("float32")

    index.add(embedding)
    ticket_texts.append(ticket_text)

    # Save to disk after adding
    faiss.write_index(index, INDEX_FILE)
    with open(TEXTS_FILE, "wb") as f:
        pickle.dump(ticket_texts, f)

def search_similar_tickets(
    query: str,
    k: int = 3
):

    if len(ticket_texts) == 0:
        return []

    query_embedding = generate_embedding(query)

    query_embedding = np.array([query_embedding] ).astype("float32")

    distances, indices = index.search( query_embedding, k )

    results = []

    for idx in indices[0]:
        # Ignore -1 indices (FAISS padding for empty slots)
        if idx != -1 and idx < len(ticket_texts):
            results.append(ticket_texts[idx])

    return results