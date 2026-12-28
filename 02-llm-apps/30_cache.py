# Support bot gets the same questions again and again. If you've already answered one, store the answer and return it next time.
## That makes zero model calls and zero embedding calls and it responds instantly. 
## A dictionary is all you need: cache[key] = (answer, sources)
## key is the question, normalized so tiny differences still match: strip spaces, lowercase and collapse repeated spaces. "Is Shipping free?" and "is SHIPPING free? " should map to same key.

from helpers import index_documents
from faq import faq, names
from rag_core import answer_question, NO_ANSWER
import rag_core

index = index_documents(faq, names)

cache = {}
stats = {"hits": 0, "misses": 0}

def normalize(text):
    return " ".join(text.strip().lower().split())

def cached_answer(question):
    key = normalize(question)
    if key in cache:
        stats["hits"] += 1
        return cache[key]
    else:
        stats["misses"] += 1
        answer, sources = answer_question(question, index)
        cache[key] = (answer, sources)
        return answer, sources

questions = [
    "Is shipping free?",
    "is shipping free?",
    "  Is   shipping FREE?  ",
    "Do I pay for delivery?",
    "Can I get a refund?",
    "Can I get a refund",
    "Can I get a refund?",
    "What are your support hours?",
]

# for q in questions:
#     answer, sources = cached_answer(q)
#     print(f"{q!r:36} -> {answer[:50]}  -> {sources}")

# print(stats)
# print("model calls made:", len(rag_core.usage_log))

## Two surprises in the output:
# Can I get a refund?      -> faq_2 0.695, faq_3 0.681    answer: correct refund text
# Can I get a refund       -> faq_2 0.692, faq_3 0.671    answer: "Sorry, I don't have information"
# Do I pay for delivery?   -> faq_1 0.669, faq_0 0.641    answer: "Sorry, I don't have information"

## 1. A missing ? flipped the answer: Retrieval returned the same trwo chunks with almost the same scores.
## Yet the model refused in one case and answered in other, even at temperature=0. LLM ouput can be sensitive to tiny prompt changes.
## This is a small example of why you evaludate on many cases, instead of trusting one run.
## 2. "Do I pay for delivery?" retrieved the right chunks. The model's refusal is defensible, because the FAQ never says that what
## standard delivery costs under Rs.500. It's a content gap in your FAQ, not a code bug.

## What this means for the cache: don't cache refusals..
## Your cache stores every result, including "Sorry, I don't have information". If the first user hits an unlucky refusal,
## every user who asks the same question gets that refusal, instantly and forever. A caches copies mistakes as faithfully as correct answers.
## Rule: Cache only good answers. Don't cache refusals, errors or empty results.

def cached_good_answer(question):
    key = normalize(question)
    if key in cache:
        stats["hits"] += 1
        return cache[key]
    else:
        stats["misses"] += 1
        answer, sources = answer_question(question, index)
        if answer != NO_ANSWER:
            cache[key] = (answer, sources)
        return answer, sources
    
questions.append("Do I pay for delivery?")

# for question in questions:
#     answer, sources = cached_good_answer(question)
#     print(f"{question!r:36} -> {answer[:50]}  -> {sources}")

# print(stats)
# print("model calls made:", len(rag_core.usage_log))

## A bug your cache just found in the bot
## For "Can I get a refund?" and "Can I get a refund", the retrieved chunks are the same, but dropping the ? produced a refusal.
## Your eval set passed 17 of 17, but none of those cases had a missing question mark. Real users type like that all the time.
## The set didn't know about this weakness, so it couldn't report it. 
## Professional habit: When you find a failure in the wild, add it to the eval set so it says fixed.

## We've added the following three cases to eval_cases.py
# {"question": "can i get a refund", "expected_source": "faq_3", "must_contain": ["refund"]},
# {"question": "is shipping free", "expected_source": "faq_1", "must_contain": ["500"]},
# {"question": "how do i cancel", "expected_source": "faq_6", "must_contain": ["My Orders"]},

## Surprisingly when we add the above questions to the eval_cases, and executed the 27_evaluation.py, it passed all the cases.
## So, the same question gave a refusal in our runs and a real answer in our eval set.
## The prompt in rag_core.py is sound (apply the context if it's relevant), and retrieval returned the same two chunks every time.
## So the variation comes from the model. Two lessons from this:
## 1. temperature=0 doesn't make the model fully deterministic. Small differences between runs can flip the output, and 
## this is most likely on borderline questions like this one. An eval that passes once doesn't prove the case is solid. A
## case needs to pass consistently. This is called a flaky test

## Measuring the flakines
import time

# question = "Can I get a refund"
# runs = 8
# refusals = 0
# for i in range(runs):
#     text, sources = answer_question(question, index)
#     refused = NO_ANSWER in text
#     refusals += refused
#     print(i + 1, "REFUSED" if refused else "answered", "|", text[:50])
#     time.sleep(5)          # stay well under 15 requests per minute
# print(f"refused {refusals} of {runs}")

## Interesting finding: During the execution, only 1 time the model answered the question, and the rest of the times it refused.
## Now change the question from "Can I get a refund" to "can I get a refund" and execute the code again.

# question = "can I get a refund"
# runs = 8
# refusals = 0
# for i in range(runs):
#     text, sources = answer_question(question, index)
#     refused = NO_ANSWER in text
#     refusals += refused
#     print(i + 1, "REFUSED" if refused else "answered", "|", text[:50])
#     time.sleep(5)          # stay well under 15 requests per minute
# print(f"refused {refusals} of {runs}")

## The lowercase version of refund question have not been refused event once.
## The exact wording "Can I get a refund" with a capital C and no ?, isn't in your eval set at all. That's why the set stayed green while the cache test caught the failure.

## If you wanted this question to be reliable, which of your earlier tools might help?
## The model refuses even though the context says refunds are issued within 10 days. It seems to read "Can I get a refund" as a yes/no eligibility question and decides the FAQ doesn't answer it, instead of using the rule that applies.
## A concrete example in the prompt (few-shot) is the right tool for showing it what you want.

## We've added exact failing word to the eval set in eval_cases.py
## Also we've added a few-shot example in the build_rag_prompt_with_few_shot and answer_question_with_few_shot in rag_core.py to show the model what you want.

## Now let's try the same question with the few-shot example.

from rag_core import answer_question_with_few_shot

question = "Can I get a refund"
runs = 8
refusals = 0
for i in range(runs):
    text, sources = answer_question_with_few_shot(question, index)
    refused = NO_ANSWER in text
    refusals += refused
    print(i + 1, "REFUSED" if refused else "answered", "|", text[:50])
    time.sleep(5)          # stay well under 15 requests per minute
print(f"refused {refusals} of {runs}")

## What's the biggest risk of adding a "answer even when the question is short or informal" instruction?
## Think about the refuse cases in the eval_cases.py
## With "answer even when the question is short or informal", there's a risk the model inventing an answer that's not in the context.
## Your three refuse cases (laptops, weather, student discount) all score below the 0.62 cutoff, so they never reach the model. They test the cutoff, not the prompt's ability to refuse.
## The prompt change you made is exactly the kind that could weaken refusals, but nothing in your current set would catch that. 
## To fix this, you need to add more refuse cases to the eval set. And we've added additional questions to the eval_cases.py to test the refusals by the model. Also tested this with temp.py.