# The exact cache missed "Do I pay for delivery?" because the text differs from "Is shipping free?".
## A semantic cache compares embeddings instead ot text. When a question arrives:
## 1. Embed it  2. Find the most similar earlier question in the cache.
## 3. If the similarity is high enough, use the cached answer with no model call. Otherwise, run full pipeline and store the new question and answer in cache.

## Two things to know:
## 1. It costs one embedding call per lookup: That's cheap, but not free like the exact cache.
## A normal pipeline would run one embedding call per question anyway for retrieval, so a cache hit saves the search and model call.
## 2. The danger is a false hit: If two different questions look "close enough", a user get someone else's answer.
## "Can I get a refund?" and "Can I return an item?" sound similar but have different answers. The threshold decides how much risk you take.

## As with the retrieval cutoff, we don't guess the threshold. We measure it first.

from helpers import embed, cosine_similarity
pairs = [
    # (question A,                     question B,                       same meaning?)
    ("Is shipping free?",             "is shipping free",                   True),
    ("Is shipping free?",             "Do I pay for delivery?",             True),
    ("What are your support hours?",  "When can I talk to someone?",        True),
    ("Can I get a refund?",           "How do I get my money back?",        True),
    ("Can I get a refund?",           "Can I return an item?",              False),
    ("Is shipping free?",             "How long does shipping take?",       False),
    ("How do I cancel an order?",     "How do I cancel my subscription?",   False),
    ("Is shipping free?",             "What's the weather today?",          False),
]

for a, b, same in pairs:
    va, vb = embed([a, b]) ## embed takes a list and returns one vector per text, so va, vb = embed([a, b]) unpacks both.
    score = cosine_similarity(va, vb)
    print(f"{score:.3f}  {'SAME' if same else 'DIFF'}  {a!r} vs {b!r}")

## Results
# SAME meaning                                                  DIFFERENT meaning
# 0.939  "Is shipping free?" / "is shipping free"               0.781  "cancel an order" / "cancel my subscription"
# 0.743  "Is shipping free?" / "Do I pay for delivery?"         0.747  "Can I get a refund?" / "Can I return an item?"
# 0.711  "Can I get a refund?" / "How do I get my money back?"  0.712  "Is shipping free?" / "How long does shipping take?"
# 0.700  "support hours" / "talk to someone"                    0.512  "Is shipping free?" / "What's the weather today?"

## No threshold separate the pairs. The paraphrases a user would actually type, such as "Do I pay for delivery?" (0.743), score lower than different-intent pairs like cancel-order vs cancel-subscription (0.781).
##  A threshold that accepted the 0.743 paraphrase would also accept the 0.781 false hit

## The decision
## The only pair that a safe threshold (say 0.90) would catch is the first one, "Is shipping free?" vs "is shipping free" (0.939). That's the same question with different capitalization, which your exact cache already handles.
## So here, a semantic cache would add cost (an embedding call per lookup) and risk (wrong answers returned instantly) for no real gain.

## That's a result worth keeping, not a failute. You tested it before shipping and the data said no.
## In practice, semantic caching can be worth it with embeddings tuned to your domain, or with a threshold validated on real traffic, or when a cheap second check confirms the match.
## With this model and this FAQ, we'll skip it

#Quiz

# Q1. You measured your real RAG pipeline: about 119 input tokens and 17 output tokens per call. Which part of the cost was bigger, and why?

# A) Output, because output tokens always make up most of the bill
# B) They were equal
# C) Input, because every call carries two FAQ chunks plus the instructions, so you send far more input tokens than you get back
# D) Neither; the cost is a flat fee per call

# Q2. Only 14 of your 17 eval questions made a model call. Why did the other 3 cost nothing?

# A) The cutoff rejected them before any model call
# B) They were served from the cache
# C) The rate limit blocked them
# D) The model refused them for free

# Q3. Why did we decide not to cache "Sorry, I don't have information about that"?

# A) Caches can't store text
# B) It's too short to be worth caching
# C) It would break the JSON
# D) The cache would then return that refusal to every later user instantly, even if it was an unlucky one-off from the model

# Q4. In the pair test, the paraphrase "Do I pay for delivery?" scored 0.743, while "cancel an order" vs "cancel my subscription" (a different meaning) scored 0.781. What does that mean for a semantic cache?

# A) A threshold of 0.5 works fine
# B) No threshold separates them: any value that accepts the real paraphrase also accepts the wrong match, so we didn't adopt it with this model
# C) The embeddings are broken
# D) Raising top_k fixes it


# Q6. In the small test (28 input tokens, 13 output tokens), output was about 65% of the cost. Why?

# A) The answer was longer than the prompt
# B) A bug in the cost function
# C) Output tokens are priced higher per token than input tokens (4x with the placeholder prices)
# D) Input tokens are free