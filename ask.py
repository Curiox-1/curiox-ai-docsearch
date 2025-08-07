from claude_api import ask_claude
from vector_store import search_similar_docs

def query_documents(question):
    docs = search_similar_docs(question)
    context = "\n".join([d['content'] for d in docs])
    answer = ask_claude(question, context)
    return {"answer": answer, "source_chunks": docs}