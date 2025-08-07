import os
import faiss
import pickle
from embed import get_embedding

index_file = "vector.index"
data_file = "vector.pkl"

if os.path.exists(index_file):
    index = faiss.read_index(index_file)
    with open(data_file, "rb") as f:
        documents = pickle.load(f)
else:
    index = faiss.IndexFlatL2(3072)
    documents = []

def search_similar_docs(question, top_k=5):
    emb = get_embedding(question)
    _, I = index.search([emb], top_k)
    return [documents[i] for i in I[0]]

def add_document(text, meta):
    emb = get_embedding(text)
    index.add([emb])
    documents.append({"content": text, "meta": meta})

def save():
    faiss.write_index(index, index_file)
    with open(data_file, "wb") as f:
        pickle.dump(documents, f)