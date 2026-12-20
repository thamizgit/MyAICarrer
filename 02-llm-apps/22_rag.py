# The model doesn't know your shop's refund policy and it can't read your files.
## RAG (retrieval-augmented generation) fixes that in four steps and we've already built two of them:

## index time (once): FAQ text -> chunks -> embeddings -> VectorIndex
## query time (each question):
## 1. Embed the question
## 2. Search the index -> top chunks
## 3. Put these chunks in the prompt, with the question
## 4. the model answers from the chunks

from helpers import embed, index_documents
from faq import faq, names


## Index the FAQ
index = index_documents(faq, names)
print("Indexing done of size: ", index.size())


question = "How long do I have to send something back?"

## Embed the question
embeds = embed(question)[0]

## Search the index -> top chunks
results = index.search(embeds, top_k=2)

for result in results:
    print(f"Score: {result['score']}, Source: {result['text']}")

def build_rag_prompt(question, results):
## Put these chunks in the prompt, with the question
    prompt = "Answer the question using only the context below. "
    for result in results:
        prompt += f"\n\n{result['text']}"

    prompt += f"\n\nQuestion: {question}"
    prompt += f"\n\nAnswer: "

    return prompt

prompt = build_rag_prompt(question, results)

## You have the prompt. Now send it to Gemini. 
## We'll re-write the above logic into a function so we can ask many questions.

from google import genai
from google.genai import types
from helpers import client
CHAT_MODEL = "gemini-3.5-flash-lite"

def answer_question(question, index):
    question_embed = embed(question)[0]
    results = index.search(question_embed, top_k=2)
    prompt = build_rag_prompt(question, results)
    response = client.models.generate_content(
        model = CHAT_MODEL,
        contents = prompt,
        config = types.GenerateContentConfig(temperature=0.0, max_output_tokens=200))
    print(f"Question: {question}\nAnswer: {response.text}")

answer_question(question, index)

## For "Do you sell laptops?", nothing in the FAQ mentions laptops
## For laptops, the model had no relevant context. It ignored instead of guessing from general knowledge. The instruction "using only the context below" did that.
answer_question("Do you sell laptops?", index)

# No Match Cutoff

## Look at what happened for laptops. Retrieval still found two chunks (return and refund) and model had decide to refuse.
## That works here, but we're paying for embedding call and a model call and relying on model to refuse every time.

## A cheaper first check is the top score. If it's below a threshold, dont call the model.
## Reply "I don't know" straight away.

## You need a number for the threshold. We pick it by measuring:

test_questions = [
    "How long do I have to send something back?",   # in the FAQ
    "Can I pay with UPI?",                          # in the FAQ
    "Do you sell laptops?",                         # shop-related, not in the FAQ
    "Is there a student discount?",                 # shop-related, not in the FAQ
    "What's the weather today?",                    # unrelated
    "Who is the prime minister of India?",          # unrelated
]

for q in test_questions:
    top = index.search(embed(q)[0], top_k=1)[0]
    print(f"{top['score']:.3f}  {q}")

## Result will look like this:
# 0.758  Can I pay with UPI?                      in FAQ
# 0.690  How long do I have to send something...  in FAQ
# 0.591  Is there a student discount?             NOT in FAQ  <- hardest
# 0.551  Do you sell laptops?                     NOT in FAQ
# 0.538  Who is the prime minister of India?      NOT in FAQ
# 0.527  What's the weather today?                NOT in FAQ

## The hardest case if student discount. It's a shop question, so it's close FAQ-like text such as "Gift cards..".
## There's a gap. The lowest in-FAQ score is 0.690 and highest out-FAQ score is 0.591 -> A threshold of about 0.64 would separate these six.

## But six question is too few
## Both in-FAQ questions were easy, because they share words with FAQ ("pay", "UPI", "send back").
## Real users paraphease, and paraphrase score lower.
## If real FAQ questions can scroe 0.60, a 0.64 cutoff would wrongly reject them.
## Rejecting a good question is also a failure: the user gets "I don't know" when we do know.

## Let's add more in-FAQ questions, worded differently:
more_in_faq = [
    "Can I get my money back?",
    "Is delivery free?",
    "What if my parcel arrives broken?",
    "When can I talk to someone?"
]

test_questions += more_in_faq


for q in test_questions:
    top = index.search(embed(q)[0], top_k=1)[0]
    print(f"{top['score']:.3f}  {q}")

## What if a real FAQ question scored 0.58 and an unrelated one scored 0.60. Then no cutoff can separate them.
## Any threshold here makes one of two mistakes:
## 1. Reject a good question (0.58) and reply "I don't know"
## 2. Accept an unrelated question (0.60) and reply "I don't know"
## The two mistakes aren't equal. In your app, the model is the safety net.
## It already refused the laptop question when it had only unrelated chunks. 
## So, lean permissive: it's better to let a weak match through and have the model refuse than to reject a question you could answer.
## The cutoff is mainly a cost saver, not the only guard.

## Using the cutoff:

MIN_SCORE = 0.62
NO_ANSWER = "Sorry, I don't have information about that."

def answer_question_with_cutoff(question, index):
    ## embed the question
    embedded_question = embed(question)[0]
    ## search the index -> top chunks
    results = index.search(embedded_question, top_k=2)
    ## if the top score is below the cutoff, return no answer
    if(results[0]['score'] < MIN_SCORE):
        print("Skipped Model Call..")
        return NO_ANSWER
    ## otherwise, build the prompt and send it to the model
    prompt = build_rag_prompt(question, results)
    response = client.models.generate_content(
        model = CHAT_MODEL,
        contents = prompt,
        config = types.GenerateContentConfig(temperature=0.0, max_output_tokens=200))
    return response.text

for q in ["Can I get my money back?",
          "Is there a student discount?",
          "Do you sell laptops?",
          "What if my parcel arrives broken?"]:
    print("Q:", q)
    print("A:", answer_question_with_cutoff(q, index))
    print()


# Show the sources

## Right now the app says what but not where it came from. For a support bot that matters.
## A user, or you, while debugging, should be able to see which FAQ entry produced the answer.
## So that, if the answer looks wrong, you can check at once whether retrieval or model was at fault.

## We already store a source name for each chunk in index_documents and search returns it as result["metadata"]["source"]

## We'll change answer_question to return both answer text and sources names.
## For the skipped case, return the no-answer text and an empty list. 

def answer_question_with_sources(question, index):
    embedded_question = embed(question)[0]
    sources = []
    results = index.search(embedded_question, top_k=2)
    if(results[0]['score'] < MIN_SCORE):
        print("Skipped Model Call..")
        return NO_ANSWER, []
    ## collect the sources names
    for result in results:
        sources.append(result["metadata"]["source"])
    prompt = build_rag_prompt(question, results)
    response = client.models.generate_content(
        model = CHAT_MODEL,
        contents = prompt,
        config = types.GenerateContentConfig(temperature=0.0, max_output_tokens=200))
    ## return the answer and sources
    return response.text, sources

text, sources = answer_question_with_sources("Can I get my money back?", index)
print(f"Answer with sources: {text} \nSources: {sources}")

# Quiz 

# Q1. At query time, what is the correct order of the RAG steps?

# A) Model answers → embed the question → search → build the prompt
# B) Embed the question → search the index → put the top chunks in the prompt → the model answers
# C) Search → embed the index → answer → embed the question
# D) Build the prompt → search → embed → answer

# Q3. The student-discount question scored 0.591 and the lowest real FAQ question scored 0.654. Where did you set the cutoff, and why is that threshold specific to your project?

# A) 0.62, in the gap between the two. Scores depend on the documents and the model, so you measure them on your own data
# B) 0.9, because scores above 0.9 are always correct
# C) 0.0, because the model refuses anyway
# D) 0.62, because that value is the same for every project

# Q4. If an in-FAQ question and an out-of-FAQ question had overlapping scores, what's the sensible approach?

# A) Raise the cutoff until everything is rejected
# B) Lean permissive and let the model's "only from the context" refusal catch the leftovers, since a wrongly rejected good question is a worse failure than one extra model call
# C) Remove the cutoff and the prompt rule
# D) Use a different programming language

# Q5. Why did the "money back" answer need top_k=2 instead of 1?

# A) The model can't read one chunk
# B) The answer combined two facts that live in different chunks, the refund timing and the return conditions
# C) top_k=1 raises an error
# D) Two chunks make the score higher

# Q6. Why return the source names along with the answer?

# A) The model needs them to answer
# B) They let a user, or you when debugging, check which FAQ entries produced the answer, and tell whether retrieval or the model was at fault
# C) They make the answer shorter
# D) They replace the cutoff