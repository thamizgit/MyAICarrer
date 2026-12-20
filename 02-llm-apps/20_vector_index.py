# Imagine you have complaints: "My payment failed", "Transaction was declined", "Payment not received".
## You convert these complaints into embeddings (vectors)
## You need somewhere to store: the vectors, the original sentences and extra information about each sentence. That is exactly what VectorIndex does.
## Think of VectorIndex as a storage box that also knows how to search.

from helpers import cosine_similarity, chunk_by_sentences, embed, length, dot, euclidean_distance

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


docs = [
    "Refunds take 10 days. Contact support if late. Refunds go to the original payment method.",
    "Shipping is free over Rs 500. Standard delivery takes 3 to 5 days. Express delivery costs Rs 99.",
]
names = ["refund_policy", "shipping_policy"]

index = index_documents(docs, names)
print(index.size())

query = "how long until I get my money back?"
for r in index.search(embed(query)[0], top_k=2):
    print(f"{r['score']:.3f}  {r['metadata']['source']}")

print(length(embed("hello")[0]))

queries = ["how long until I get my money back?", "how much does fast delivery cost?", "what's the weather today?"]
for query in queries:
    for r in index.search(embed(query)[0], top_k=2, metric="dot"):
        print(f"metric: dot, {r['metadata']['source']} {r['score']:.3f}")
    for r in index.search(embed(query)[0], top_k=2, metric="cosine"):
        print(f"metric: cosine, {r['metadata']['source']} {r['score']:.3f}")
    for r in index.search(embed(query)[0], top_k=2, metric="euclidean"):
        print(f"metric: euclidean, {r['metadata']['source']} {r['score']:.3f}")

# The weather query is the important one. Your output shows shipping_policy 0.462 against refund_policy 0.460. 
# A vector search always returns something, even when nothing is relevant. Compare the gaps:
#Query	Top score	2nd	Gap
Money back
0.688   0.536       0.152
Fast delivery
0.685   0.536       0.149
Weather 
0.462   0.460       0.002
# Two signals show "no real match": a low top score and a tiny gap between first and second. 
# Remember the earlier rule: pick a cutoff by testing on your own data, since scores differ between models


# QUIZ

# Q1. Why split a long document into chunks before embedding?

# A) APIs reject long text
# B) One vector for a whole document averages many topics and matches none well; chunks let search return the specific passage
# C) Chunks make cosine similarity faster
# D) Chunking removes duplicates

# Q2. In your chunk_text run, d appeared in two chunks. Why do we want overlap?

# A) To make chunks shorter
# B) So a thought cut at a chunk boundary still appears whole in the next chunk
# C) To remove the final short chunk
# D) To speed up embedding

# Q3. Your measured vector length was about 1.0. What follows, and what did your output show?

# A) Dot product and cosine give the same scores, as in your 0.688 / 0.688 rows
# B) Dot product is always double the cosine
# C) Euclidean distance becomes zero
# D) Nothing; the metrics always differ

# Q4. For "what's the weather today?", your search returned a top score of 0.462 and a second score of 0.460. What does that show?

# A) The search returns an empty list when nothing matches
# B) A search always returns the closest items; a low top score and a tiny gap signal there's no real match
# C) The embedding failed
# D) The weather query matched shipping policy well

# Q5. In VectorIndex.search, what does scores.sort(key=lambda x: x[1], reverse=True) do?

# A) Sorts the (index, score) pairs by score, highest first
# B) Sorts by index number
# C) Sorts the texts alphabetically
# D) Removes low scores
