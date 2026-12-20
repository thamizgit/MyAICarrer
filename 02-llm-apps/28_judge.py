# LLM-as-judge
## For the question "Can I get a refund?", this case's must_contain is "10 days", but what if the bot says "Within ten days of receiving your return"?
## A check for "10 days" fails on a correct answer.
## The common fix is to ask a model to grade the answer against the fact it should contain. It's called LLM-as-judge.

from pydantic import BaseModel
from google.genai import types
from helpers import client

class Verdict(BaseModel):
    passed: bool
    reason: str

def judge(question, answer, expected_fact):
    prompt = f""" You are grading a support bot's answer.
    Question: {question}
    Bot answer: {answer}
    The answer must be consisten with this fact: {expected_fact}

    Rules: pass only if the answer states the fact or clearly agrees with it.
    Fail if it contradicts the fact, says "I don't know", or leaves the key part out.
    Different wording or number formats (e.g. "ten" vs "10") are fine. """

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = prompt,
        config = types.GenerateContentConfig(
            temperature = 0.0,
            response_mime_type = "application/json",
            response_schema = Verdict,
        )
    )

    ## response.parsed returns a Verdict object, so you read v.passed and v.reason
    return response.parsed

tests = [
    ("Is credit card accepted?",    "Yes",                                   "credit cards are accepted"),
    ("Is credit card accepted?",    "No, we only accept UPI.",               "credit cards are accepted"),
    ("How long does a refund take?", "Refunds take 30 days.",                "refunds are issued within 10 days"),
    ("How long does a refund take?", "Within ten days of receiving the return.", "refunds are issued within 10 days"),
]
for q, a, fact in tests:
    v = judge(q, a, fact)
    print("PASS" if v.passed else "FAIL", "|", a)
    print("     reason:", v.reason)

## The judge is also a model, so it can be wrong. How would you check that the judge itself is reliable?
## run the judge on cases where you already know the right verdict (one clear pass, one clear fail, and one tricky wording each) and confirm that it agrees.
## If it ever disagrees, read its reason, then tighten the grading rules in the prompt.
## Then your judge has been tested before you trust it on 100 answers you haven't read

#Quiz

# Q1. Why have an eval set at all, instead of trying a few questions by hand?

# A) Models change every day
# B) After a change (cutoff, prompt, model), you can re-run all cases and see whether it helped or hurt, without re-reading every answer
# C) It makes the app faster
# D) The API requires it

# Q2. Your eval set had easy, paraphrased and should-refuse cases. Why include should-refuse cases?

# A) They're the easiest to pass
# B) The bot must also say "I don't know" correctly, and without those cases a cutoff of 0 would score a perfect 100%
# C) They test the embedding size
# D) They lower the cost

# Q3. In the cutoff sweep, 0.50 gave refusals 0/3 and 0.70 gave answerable 10/14. What does this show?

# A) The higher the cutoff, the better
# B) A too-low cutoff lets junk through to the model, a too-high one rejects questions the bot could answer, so you choose from the window in between by measurement
# C) The cutoff doesn't matter
# D) Lower is always safer

# Q4. "Can I get a refund?" failed at top_k=1 but passed at top_k=2. What does this show?

# A) The embedding model is broken
# B) The return policy ranked above the refund policy, and giving the model two chunks recovers it; the eval exposed a problem that casual testing hid
# C) top_k has no effect
# D) The refund entry was missing

# Q5. "Can I return after a month?" failed in the full-pipeline run but passed retrieval. What kind of failure was it?

# A) A retrieval failure
# B) A bot failure: retrieval found the right chunk, but the prompt made the model refuse, which only an end-to-end check can find
# C) A test failure
# D) An index failure

# Q6. "Is credit card accepted?" answered "Yes" but failed the must_contain: ["credit card"] check. What was wrong?

# A) The bot's answer was wrong
# B) The test was too strict; the answer was right, so you fix the test, not the bot
# C) The cutoff was too low
# D) Nothing; "Yes" is never correct

# Q7. After changing the prompt, why re-run all 17 cases and not just the one you fixed?

# A) It's required by Python
# B) A fix can break other cases (for example, the refuse cases), and only the full run shows it
# C) It makes the score higher
# D) The cases cache each other

# Q8. When is LLM-as-judge better than a must_contain string check?

# A) Always, it's free
# B) When a correct answer can be phrased many ways (like "ten days" vs "10 days"); string checks are still better for exact values, and the judge must itself be tested on cases with known verdicts
# C) Never
# D) Only for translating