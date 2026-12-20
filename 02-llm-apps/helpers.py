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

class VectorIndex:
    # __init__ runs when you create one: index = VectorIndex(). It sets up three empty lists.
    def __init__(self):
        # self means "this particular index". self.vectors is the vectors list that belongs to it.
        self.vectors = []
        self.texts = []
        self.metadata = []
    
    #  Every method takes self as its first parameter, but you don't pass it when you call: index.add(...)
    def add(self, vector, text, metadata=None):
        self.vectors.append(vector)
        self.texts.append(text)
        self.metadata.append(metadata or {})
    
    def search(self, query_vector, top_k=5, metric="cosine"):
        scores = []
        # enumerate(list) gives (position, item) pairs, so you know which text a score belongs to.
        for i, vect in enumerate(self.vectors):
            if metric == "cosine":
                score = cosine_similarity(query_vector, vect)   
            elif metric == "dot":
                score = dot(query_vector, vect)
            elif metric == "euclidean":
                score = -1 * euclidean_distance(query_vector, vect)
            else:
                raise ValueError(f"Invalid metric: {metric}")
            scores.append((i, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        results = []
        for i, score in scores[:top_k]:
            results.append({
                "text": self.texts[i],
                "score": score,
                "metadata": self.metadata[i]
            })
        return results
    
    def size(self):
        return len(self.vectors)

# Example usage:
def index_documents(documents, names):
    index = VectorIndex()
    for doc, name in zip(documents, names):
        chunks = chunk_by_sentences(doc)
        vectors = embed(chunks)
        for chunk, vec in zip(chunks, vectors):
            index.add(vec, chunk, {"source": name})
    return index
