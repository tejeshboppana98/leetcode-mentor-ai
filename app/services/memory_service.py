import faiss
import numpy as np
import hashlib

dimension = 32  # MUST match embedding size
index = faiss.IndexFlatL2(dimension)
memory_store = {}

def _embed(text: str):
    h = hashlib.sha256(text.encode()).digest()
    vec = np.frombuffer(h, dtype=np.uint8).astype("float32")
    return vec  # exactly 32 dims

def store_memory(conversation_id: str, user: str, bot: str):
    text = f"{user} {bot}"
    embedding = _embed(text)
    index.add(np.array([embedding]))
    memory_store[index.ntotal - 1] = (conversation_id, text)

def retrieve_memory(conversation_id: str, query: str) -> str:
    if index.ntotal == 0:
        return ""

    query_vec = _embed(query)
    _, indices = index.search(np.array([query_vec]), 3)

    results = []
    for idx in indices[0]:
        cid, text = memory_store.get(idx, (None, None))
        if cid == conversation_id:
            results.append(text)

    return "\n".join(results)
