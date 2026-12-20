# Let's apply cosine function on real vectors returned by a model.
import os
import math
from dotenv import load_dotenv
from google import genai

load_dotenv()

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def length(a):
    return math.sqrt(sum(x*x for x in a))

def cosine(a,b):
    return dot(a,b) / (length(a) * length(b))

MODEL = "gemini-embedding-001"

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

## embed(texts) takes a list of strings and returns a list of vectors, one per string, in the same order.
## Sending several texts in one call is cheaper and faster than one call per text.
def embed(texts):
    response = client.models.embed_content(
        model=MODEL,
        contents=texts
    )
    return [item.values for item in response.embeddings]

texts = [
    "my payment didn't go through",
    "transaction was declined",
    "my payment arrived on time",
]
vectors = embed(texts)

print(len(vectors), len(vectors[0]))

## absolute number means little, because every pair of English sentences scores fairly high with this model.
## Only the ranking is reliable: which candidate is closest. So for search, you sort by score and take the top few, instead of saying "anything above 0.8 is a match"
## If you need a cutoff, you test it on your own data and pick it from real examples.
## Different embedding models also spread scores differently, so a cutoff doesn't transfer between them.
print(round(cosine(vectors[0], vectors[1]), 3))
print(round(cosine(vectors[0], vectors[2]), 3))


## Cosine isn't the only option. 
## Cosine - dot ÷ (length × length) - higher is better
## Dot - multiply and add - higher is better
## Euclidean - square root of sum of squares - lower is better
def euclidean_distance(a,b):
    return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
## If vectors are normalized (length exactly 1), dot product and cosine give the same ranking, 
## because the lengths in cosine's denominator are both 1. That makes dot product the faster choice.