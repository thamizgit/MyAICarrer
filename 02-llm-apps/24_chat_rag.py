# Putting all the learned pieces together into one function: Rewrite, search, cutoff, answer and sources.

from google.genai import types
from helpers import client, embed, index_documents
from faq import faq, names

CHAT_MODEL = "gemini-3.5-flash-lite"
MIN_SCORE = 0.62
NO_ANSWER = "Sorry, I don't have information about that."

index = index_documents(faq, names)

def rewrite_question(history, question):
    summarized_history = "\n".join([f"{h['role']}: {h['content']}" for h in history])
    prompt = f"""
    You are a helpful assistant who re-writes the user's latest question into a standalone question, using the chat history.
    History: {summarized_history}
    User's latest question: {question}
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

def build_rag_prompt(question, results):
    return f"""
    Answer only based on the following context.
    If the question is not about the context, say {NO_ANSWER}

    Context:
    {"\n".join([r['text'] for r in results])}

    Question: {question}
    Answer:
    """

def chat(question, history, index):
    """Returns (answer, sources). Updates history with the new turn."""
    # 1. If history is not empty, rewrite the question. Otherwise keep it as is.
    original_question = question
    if len(history) != 0:
        question = rewrite_question(history, question)

    #2. Embed and search the index.
    embedded_question = embed(question)[0]
    results = index.search(embedded_question, top_k=2)

    #3. If the top score is below the cutoff, return no answer and an empty list.
    if results[0]['score'] < MIN_SCORE:
        print("Skipped Model Call..")
        history.append({"role": "user", "content": original_question})
        history.append({"role": "assistant", "content": NO_ANSWER})
        return NO_ANSWER, []

    #4. Build the RAG prompt and call the model.
    prompt = build_rag_prompt(question, results)
    response = client.models.generate_content(
        model = CHAT_MODEL,
        contents = prompt,
        config = types.GenerateContentConfig(temperature=0.0, max_output_tokens=200)
    )

    #5. Append the user turn and assistant response to history.
    history.append({"role": "user", "content": original_question})
    history.append({"role": "assistant", "content": response.text.strip()})

    #6. Return the answer and sources.
    sources = [r["metadata"]["source"] for r in results]
    return response.text.strip(), sources


history = []
for q in ["How long does express delivery take?",
          "And what does it cost?",
          "Is it free if I spend more than 500?",
          "What's the weather like?"]:
    answer, sources = chat(q, history, index)
    print("Q:", q)
    print("A:", answer)
    print("Sources:", sources, "\n")

#Quiz

# Q1. "And what does it cost?" scored 0.574 and returned the wrong chunks. Why?

# A) The index was empty
# B) The search saw only those words, with no mention of express delivery, because the follow-up depends on the chat history
# C) The cutoff was too high
# D) Embeddings can't process questions

# Q2. What does query rewriting do?

# A) It makes the model answer faster
# B) It turns the latest message into a standalone question using the history, and the search runs on that
# C) It translates the question into another language
# D) It deletes old history

# Q4. The rewrite prompt includes "Return only the question, nothing else". What goes wrong without it?

# A) Nothing, the model never adds extra text
# B) The model might reply "Here is the rewritten question: ...", and that whole string would be embedded and searched
# C) The cutoff turns off
# D) The history is deleted

# Q5. In chat, why do we store the original question in the history instead of the rewritten one?

# A) It uses fewer tokens
# B) It's what the user actually said, and the assistant's reply and later follow-ups refer to the user's real words; the rewrite is only a search aid
# C) The model requires it
# D) It makes the cutoff work

# Q6. In turn 3 retrieval found faq_1 (score above the cutoff) but the answer was NO_ANSWER. What does this show?

# A) The cutoff failed
# B) Retrieval passing the cutoff only means related text was found; the model can still decide the text doesn't answer the question, which is the second safety layer
# C) The model ignored the context
# D) The index was broken