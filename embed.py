import openai
import os

openai.api_key = os.environ.get("OPENAI_API_KEY")

def get_embedding(text):
    res = openai.Embedding.create(input=[text], model="text-embedding-3-large")
    return res["data"][0]["embedding"]