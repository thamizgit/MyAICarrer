import os
import sys

# The shared modules (helpers, faq, rag_core, guards) live in ../02-llm-apps
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "02-llm-apps"))

from helpers import index_documents
from faq import faq, names
from rag_core import answer_question_with_few_shot, NO_ANSWER
from guards import check_input, check_output
import time

index = index_documents(faq, names)
cache = {}
log = [] 

def normalize(text):
    return " ".join(text.strip().lower().split())

def handle_request(question):
    start = time.time()
    result = ""
    reply = NO_ANSWER

    ok, reason = check_input(question)
    if not ok:
        result = "blocked_input"
    elif normalize(question) in cache:
        result = "cache_hit"
        reply = cache[normalize(question)]
    else:
        text, sources = answer_question_with_few_shot(question, index)
        if text.startswith("Answer:"):
            text = text[len("Answer:"):].strip()
        ok, reason = check_output(text)
        if not ok:
            result = "blocked_output"
        elif text == NO_ANSWER:
            result = "refused"
        else:
            reply = text
            result = "answered"
            cache[normalize(question)] = text
    
    log.append({
        "question": question[:30],
        "result": result,
        "seconds": round(time.time() - start, 2)})
    
    return reply