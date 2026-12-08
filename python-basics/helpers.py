import math
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-embedding-001"

def clean(text):
    return text.strip().lower()

def build_prompt(task, text):
    return f"{task}:\n\n{clean(text)}"

def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) # zip(a, b) pairs up items at the same position in a and b

def length(a):
    return math.sqrt(sum(x*x for x in a))

def cosine_similarity(a,b):
    return dot(a,b) / (length(a) * length(b))

def euclidean_distance(a,b):
    return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))

def chunk_by_sentences(text, max_words = 200):
    sentences = text.replace("\n", " ").split(".")
    sentences = [s.strip() + "." for s in sentences if s.strip()]
    chunks = []
    current = []
    for sentence in sentences:
        if len(current) + len(sentence.split()) > max_words:
            chunks.append(" ".join(current))
            current = []
        current.append(sentence)
    if current:
        chunks.append(" ".join(current))
    return chunks

def embed(texts):
    response = client.models.embed_content(
        model=MODEL,
        contents=texts
    )
    return [item.values for item in response.embeddings]