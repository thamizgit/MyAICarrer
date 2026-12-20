# The model has no memory between calls. Each call, it sees only the text you send, and that text is whole context.
## It includes system prompt, conversation history, retrieved chunks (RAG) and the user's question.
## The model's reply has to fit in the same window. So every call has a budget.
## window size  =  system + history + retrieved text + question  +  room for the answer

# The unit here is 'token", not the word. It's roughly 3/4 of an English word but exact count depends on the model's tokenizer.
## Below is an example of counting tokens using gemini-3.5-flash-lite model
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

def count(text):
    result = client.models.count_tokens(model = MODEL, contents = text)
    return result.total_tokens

## A rule of thumb for English is about 1.1 to 1.5 tokens per word. Use it for rough estimates. For exact count, call count_tokens() method.
samples = [
    "Hello",
    "Hello, how are you today?",
    "The quick brown fox jumps over the lazy dog. " * 10,
    "நான் தமிழ் கற்றுக்கொள்கிறேன்", ## Tamil costs about twice as much as English. The tokenizer was built mostly on English text, so it splits Tamil into small pieces.
]

for s in samples:
    words = len(s.split())
    tokens = count(s)
    print(f"Words: {words}, Tokens: {tokens}")

## For your app this matters in two ways:
## Budget: A 1,000-token window holds fewer Tamil words than English words.
## Cost: You pay per token, so Tamil prompts cost more than the same amount of English.

# Budget
## Suppose the model's window is 1000 tokens:
## System prompt: 120 tokens
## History: 450 tokens
## Retrieved chunks: 300 tokens
## Question: 40 tokens
## -------------------------------
## Used: 910 tokens
## Reply room: 90 tokens   <- all that's left for the answer
## The model's answer has to fit in the window. If you send 990 tokens, it has about 10 tokens to reply with and the answer gets cut off.

WINDOW = 1000
RESERVE = 200 # always keep this much space for reply

parts = {
    "system": "You are a helpful support assistant for an online shop.",
    "history": "user: Where is my order?\nassistant: Let me check. What is your order number?\n" * 6,
    "retrieved": "Orders ship within 2 business days. Standard delivery takes 3 to 5 days. " * 4,
    "question": "Can I change my delivery address?",
}

total_tokens = 0
for name, item in parts.items():
    token_count = count(item)
    print(f"{name:<10} {token_count:>4} tokens")
    total_tokens += token_count
available = WINDOW - RESERVE - total_tokens
if(available < 0):
    print(f"OVER BUDGET by {abs(available)} tokens")
else:
    print(f"OK, {available} tokens to spare.")


# What happens when history outgrows the budget.
## a chat adds two messages per turn. History is the part that only grows.
## With 579 tokens to spare, you'd go over after roughly 20 more turns. Then you must drop something.

## Simplest strategy is sliding window: keep the newest turns and drop the oldest.
## Recent turns matter most for the next answer, which is why this works.

history = [
    {"role": "user", "content": "Where is my order?"},
    {"role": "assistant", "content": "Let me check. What is your order number?"},
    {"role": "user", "content": "It is 4821."},
    {"role": "assistant", "content": "Thanks. It shipped yesterday and arrives Friday."},
    {"role": "user", "content": "Can I change the delivery address?"},
    {"role": "assistant", "content": "Not after shipping, but you can redirect it at the courier site."},
]

def trim_history(history, max_tokens):
    trimmed = []
    total_tokens = 0
    for item in reversed(history):
        total_tokens += count(f"{item['role']}: {item['content']}")
        if total_tokens > max_tokens:
            break
        trimmed.append(item)
    return list(reversed(trimmed))

for limit in [200, 60, 30]:
    kept = trim_history(history, limit)
    print(limit, "->", len(kept), "turns kept")
    print("   first kept:", kept[0]["content"] if kept else None)

## Two limits of sliding window:

## The oldest turns are lost: If the user gave their order number in turn 1 and it gets dropped, the model forgets it
## The fix is to summarize old turns instead of deleting them: ask the model to turn them into few lines and put those lines at top of the context.

## If the cut lands on an assistant message, the history starts with an assistant reply that has no question before it. 
## Real apps often fix this by dropping to the next user turn.

# Summarizing old turns

def summarize(turns):
    text = "\n".join(f"{t['role']}: {t['content']}" for t in turns)
    prompt = (
        "Summarize this conversation in at most 2 short sentences. "
        "Keep names, numbers and decisions.\n\n" + text
    )

    response = client.models.generate_content(model = MODEL, contents = prompt)
    return response.text

kept = trim_history(history, 30)
dropped = history[: len(history) - len(kept)]
summary = summarize(dropped)
print("Summary of dropped turns: " + summary)
print("Summary tokens count: " + str(count(summary)))
print("Token count of plain dropped text: " + str(count( "\n".join(f"{t['role']}: {t['content']}" for t in dropped))))

## Two costs to know about:
## Summarizing is a model call. It adds latency and cost. So you do it only when history passes a threshold, not on every turn.
## A summary can lose details. The model may drop something that matters later. 


# Ordering the context
## Models pay attention to the start and end of context. Information buried in middle gets used less reliably.

## What to do:
## Put the stable instructions (the system prompt) at the start.
## Put the question, and the most relevant retrieved chunk, at the end.
## Put the lease relevant material in the middle.

docs = ["A (best)", "B", "C", "D", "E (worst)"]
scores = [0.95, 0.70, 0.60, 0.50, 0.20]

def reorder(items, scores):
    reordered = []
    # 1. sort items by score, highest first
    # 2. put them alternately at the front and at the back, so the best end up at the edges
    sorted_items = sorted(items, key=lambda x: scores[items.index(x)], reverse=True)
    batch1 = sorted_items[::2]
    print(batch1)
    batch2 = list(reversed(sorted_items[1::2]))
    print(batch2)
    return batch1 + batch2

print(reorder(docs, scores))


# Quiz

# Q1. A model call has no memory of earlier calls. How does a chat app make the model "remember" the conversation?
# A) The model stores it on the server
# B) The app re-sends the history as part of the context on every call
# C) The API key carries the history
# D) Embeddings are used automatically

# Q2. Your Tamil sentence had 3 words and 7 tokens, while the English fox text had 90 words and 102 tokens. What does this mean for an app?
# A) Tamil is cheaper
# B) Token counts are the same for every language
# C) The same budget fits fewer Tamil words, and Tamil costs more per word
# D) Tamil can't be sent to the model

# Q3. Your budget was WINDOW - RESERVE - total. What is RESERVE for?

# A) Space for the model's reply, which also has to fit in the window
# B) A safety margin for the API key
# C) The size of the system prompt
# D) Space for embeddings

# Q4. In trim_history with max_tokens=30, you kept 2 turns. Which ones, and why those?

# A) The first two, because they set the topic
# B) The two newest, because the newest turns matter most for the next answer
# C) The two longest
# D) Random ones

# Q5. Your summary kept the order number 4821 and cut 44 tokens to 15. What made sure the number was kept?

# A) The model always keeps numbers
# B) The prompt told it: "Keep names, numbers and decisions"
# C) count_tokens keeps numbers
# D) Summaries are lossless

# Q6. In reorder, why do the best items go at the start and end, with the worst in the middle?

# A) Models pay the most attention to the start and end of the context, and the middle is used less reliably
# B) It's alphabetical
# C) The API requires it
# D) It reduces token count