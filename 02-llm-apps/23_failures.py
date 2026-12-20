from helpers import embed, index_documents
from faq import faq, names

index = index_documents(faq, names)
print("Indexing done of size: ", index.size())

## The second string in each tuple is the FAQ entry that should come first
tests = [
    ("How do I cancel?",                                   "faq_6"),
    ("COD limit?",                                         "faq_5"),
    ("What about express?",                                "faq_0"),
    ("Can I use a gift card for cash on delivery?",        "faq_4"),
    ("I want my money back for a broken item",             "faq_7"),
    ("Is Rs 99 charged for fast shipping?",                "faq_0"),
]

# for question, expected in tests:
#     results = index.search(embed(question)[0], top_k=3)
#     top = results[0]
#     sources = [r["metadata"]["source"] for r in results]
#     ok = "OK  " if top["metadata"]["source"] == expected else "FAIL"
#     print(f"{ok} {top['score']:.3f}  {question}")
#     print(f"      expected {expected}, got {sources}")

## Predict:
## Which of the six do you think will FAIL? Pick your top two suspects and say why.
## For the fails, will the correct entry still appear somewhere in the top 3?


# Two harder tests:

## Two failures are common in real apps:
## 1. Follow-up questions: In a chat, the user says "And what does it cost?", The search sees only those words, with no mention of express delivery.
## 2. Exact codes and names: Embeddings capture meaning, not spelling. Coupon code, SKUs and error codes can look alike to them.

extra = [
    "Coupon WELCOME10 gives 10 percent off your first order.",
    "Coupon SAVE20 gives Rs 20 off orders above Rs 200.",
    "Coupon FREESHIP waives the delivery fee on orders above Rs 300.",
]

docs = faq + extra
names = [f"faq_{i}" for i in range(len(docs))]
index = index_documents(docs, names)
print("Indexing done of size: ", index.size())

tests2 = [
    # (query, expected source)
    ("And what does it cost?",          "faq_0"),    # a follow-up to a question about express delivery
    ("What does SAVE20 do?",            "faq_11"),
    ("What does FREESHIP do?",          "faq_12"),
    ("How do I get 10% off?",           "faq_10"),
]


# for question, expected in tests2:
#     results = index.search(embed(question)[0], top_k=3)
#     sources = [r["metadata"]["source"] for r in results]
#     ok = "OK  " if sources[0] == expected else "FAIL"
#     print(f"{ok} {results[0]['score']:.3f}  {question}")
#     print(f"      expected {expected}, got {sources}")

## From the above tests, the follow up question will fail with low score of 0.574. It'll also found wrong things, as it gives search nothing to go on.
## Under you 0.62 cutoff, the bot would have told a real customer "I don't have information about that."


# Query Re-writing
## Before searching, ask the model to rewrite the user's latest question into a standalong question, using the chat history.
## The search then runs on the rewritten question.

# history:  user: How long does express delivery take?
#           assistant: 1 to 2 days.
# user:     And what does it cost?
# rewrite:  How much does express delivery cost?     <- this goes to the search

## This costs one extra model call per turn, so it's worth it only for chat apps where follow-ups happen.

from helpers import client
from google.genai import types

CHAT_MODEL = "gemini-3.5-flash-lite"

history = [
    {"role": "user", "content": "How long does express delivery take?"},
    {"role": "assistant", "content": "Express delivery takes 1 to 2 days."},
]

def rewrite_question(history, question):
    summarized_history = [f"{h['role']}: {h['content']}" for h in history]
    prompt = f"""
    You are a helpful assistant that re-writes the user's latest question into a standalone question, using the chat history.
    The user's latest question is: {question}
    The chat history is:
    {"\n".join(summarized_history)}
    Please rewrite the user's latest question into a standalone question.
    If it is already standalone, return it unchanged.
    Return only the question, nothing else.
    """
    response = client.models.generate_content(
        model = CHAT_MODEL,
        contents = prompt,
        config = types.GenerateContentConfig(temperature=0.0, max_output_tokens=200)
    )

    return response.text.strip()


tests = ["And what does it cost?", "How do I cancel an order?"]
for q in tests:
    print(q, "->", rewrite_question(history, q))

rewritten = rewrite_question(history, "And what does it cost?")
results = index.search(embed(rewritten)[0], top_k=3)
print([r["metadata"]["source"] for r in results], round(results[0]["score"], 3))