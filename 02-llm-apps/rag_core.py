from helpers import embed, client
from google.genai import types

CHAT_MODEL = "gemini-3.5-flash-lite"
MIN_SCORE = 0.62
NO_ANSWER = "Sorry, I don't have information about that."

def build_rag_prompt(question, results):
    return f"""
    Answer using only the following context.
    If the context has a rule or fact that applies to the question, apply it and answer.
    Only if the context has nothing relevant, say exactly: {NO_ANSWER}

    Context:
    {"\n".join([r['text'] for r in results])}

    Question: {question}
    Answer:
    """

def answer_question(question, index, min_score=MIN_SCORE):
    embedded_question = embed(question)[0]
    results = index.search(embedded_question, top_k=2)
    if(results[0]['score'] < min_score):
        return NO_ANSWER, []
    prompt = build_rag_prompt(question, results)
    sources = [r['metadata']['source'] for r in results]
    response = client.models.generate_content(
        model=CHAT_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.0, max_output_tokens=200)
    )
    return response.text, sources