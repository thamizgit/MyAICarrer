# So far, We have tested by running a few questions and reading the output. That works at small scale, but it fails as soon as we change something (cutoff, prompt or model)
## You can't tell whether the change helped or hurt without re-reading every answer

## 1. Test set: A table of questions, each with answer or source you expect.
## 2. Measure Retrieval: An automatic score: does right FAQ entry appear in top results? No model call needed, so it's free and fast.
## 3. Measure Answers. Check for key facts (like "14 days") with simple string checks first, then LLM-as-judge for answers that can be phrased many ways.
## 4. Change something and compare. Try cutoff 0.55, 0.62 and 0.70 and see the score move. That shows the value of test set.

# Test Set

## An eval set is just a list of cases:
EVAL_SET = {
    "question": "Can I get my money back?",
    "expected_source": "faq_3",
    "must_contain": ["10 days"]
}

## A good set has three kinds of cases:
## Easy: the question uses FAQ's own words.
## Paraphrased or hard: differnet wording or the two-topic gift-card question.
## Should refuse: nothing in FAQ answers it. Here expected_source is None.

## Write the cases yoursef. The cases you invent are the part of work that teaches you where your system is weak.
## Cases are written in eval_cases.py

## Measure Retrieval

from helpers import embed, index_documents
from faq import faq, names
from eval_cases import cases

MIN_SCORE = 0.62
index = index_documents(faq, names)

def eval_retrieval(cases, top_k=2, min_score=MIN_SCORE):
    hits = 0
    answerable = 0
    refused_ok = 0
    refusals = 0
    failures = []

    for case in cases:
        results = index.search(embed(case["question"])[0], top_k=top_k)
        top_score = results[0]['score']
        sources = [r['metadata']['source'] for r in results]
    
        if case['expected_source'] is None:
            refusals += 1
            if top_score < min_score:
                refused_ok += 1
            else:
                failures.append(
                    {
                        "question": case['question'],
                        "expected": None,
                        "got": sources,
                        "score": top_score
                    }
                )
        else:
            answerable += 1
            if case['expected_source'] not in sources or top_score < min_score:
                failures.append(
                    {
                        "question": case['question'],
                        "expected": case['expected_source'],
                        "got": sources,
                        "score": top_score
                    }
                )
            else:
                hits += 1
        
    print(f"retrieval hit rate: {hits}/{answerable}")
    print(f"correct refusals:   {refused_ok}/{refusals}")
    for f in failures:
        print("  FAIL:", f)


# eval_retrieval(cases)

## The result will be 14/14 retrieval hits and 3/3 correct refusals.
## 1. 100% doesn't mean the app is perfect. It means the 17 cases are all passable. 
## A test set that never fails can't tell us when a change make things worse or whether a change helped. Real eval sets grow when you find a failure.
## For example, the follow-up "And what does it cost?" from Lesson 07 belongs in a chat eval, which we haven't built.
## 2. pass/fail view hides how closes each case was. A case that passes at 0.63 against a 0.62 cutoff is fragile. One at 0.75 is safe. A bare count can't show that.

## We'll slighly tweak the eval_retrieval function to check for tighest margin on each sides.
## Add answerable_scores and refusal_scores lists and print the min and max of them respectively.

def eval_retrieval_with_margins(cases, top_k=2, min_score=MIN_SCORE):
    hits = 0
    answerable = 0
    refused_ok = 0
    refusals = 0
    failures = []

    answerable_scores = []
    refusal_scores = []

    for case in cases:
        results = index.search(embed(case["question"])[0], top_k=top_k)
        top_score = results[0]['score']
        sources = [r['metadata']['source'] for r in results]
    
        if case['expected_source'] is None:
            refusals += 1
            if top_score < min_score:
                refused_ok += 1
                refusal_scores.append(top_score)
            else:
                failures.append(
                    {
                        "question": case['question'],
                        "expected": None,
                        "got": sources,
                        "score": top_score
                    }
                )
        else:
            answerable += 1
            if case['expected_source'] not in sources or top_score < min_score:
                failures.append(
                    {
                        "question": case['question'],
                        "expected": case['expected_source'],
                        "got": sources,
                        "score": top_score
                    }
                )
            else:
                hits += 1
                answerable_scores.append(top_score)
        
    print(f"retrieval hit rate: {hits}/{answerable}")
    print(f"correct refusals:   {refused_ok}/{refusals}")

    #   answerable_scores: top_score of every answerable case
    #   refuse_scores:     top_score of every refuse case
    if len(answerable_scores) > 0:
        print(f"lowest answerable score: {min(answerable_scores):.3f}")
    if len(refusal_scores) > 0:
        print(f"highest refusal score:    {max(refusal_scores):.3f}")

    for f in failures:
        print("  FAIL:", f)



## We also haven't run the top-1 comparison yet. Let's try that now.

# for k in (1, 2):
#     print(f"--- top_k={k} ---")
#     eval_retrieval_with_margins(cases, top_k=k)
        
##  The failure is an easy case, "Can I get a refund?". The retrieval returned the return policy (faq_2) ahead of the refund policy (faq_3), at a confident 0.695. The words "get a refund" are close in meaning to "return an item".
##  That's why top_k=2 matters. With two chunks the model gets both entries and can answer correctly. A top-1 setup would have given a plausible but wrong answer. Without the eval, you'd never have seen it.

## Our margins are thin. The lowest answerable score is 0.641, which is 0.021 above your 0.62 cutoff. The highest refusal score is 0.591, which is 0.029 below.
## All 17 cases fit between 0.591 and 0.641, so the 0.62 cutoff passes, but a new real-world question could land inside that narrow band.

# Use the eval to choose the cutoff
## This is the payoff of an eval set. Earlier we picked 0.62 by looking at six question by eye. 
## Now you can sweep the cutoff and see the trade-off in numbers. It needs no model calls, only the embeddings, so it's free.

# for m in [0.50, 0.55, 0.60, 0.62, 0.65, 0.70]:
#     print(f"--- min_score={m} ---")
#     eval_retrieval_with_margins(cases, top_k=2, min_score=m)

## Findings of above code's results:
## A low cutoff fails on refusals. Junk get through to the model.
## A high cutoff fails on answerable cases. The bot says "I dont know" for things it could answer.
## The working window is 0.60 to 0.64, between the highest refusal score (0.591) and the lowest answerable score (0.641). Your 0.62 sits near the middle, which is a good choice.


# Measure the answers, not just the retrieval

## Retrieval can be perfect, but the answer still wrong, because the model might ignore the context or phrase it badly.
## Two checks:
## 1. Answerable cases: the answer contains every string in must_contain (ignoring case)
## 2. Refuse cases: the answer is the no-answer text.

from rag_core import answer_question, NO_ANSWER, answer_question_with_few_shot

passed = 0
for case in cases:
    # text, sources = answer_question(case["question"], index)
    text, sources = answer_question_with_few_shot(case["question"], index)
    low = text.lower()
    if case["expected_source"] is None:
        ok = NO_ANSWER.lower() in low   # TODO: is this too strict? see the prediction below
    else:
        ok = all(s.lower() in low for s in case["must_contain"])
    passed += ok
    print("PASS" if ok else "FAIL", "|", case["question"])
    if not ok:
        print("      answer:", text)

print(f"\nanswer pass rate: {passed}/{len(cases)}")

## From the above code, the "Can I return after a month?" question is wrongly rejected (failed).
## Retrieval did its job, the score was 0.641  (above0 > 0.62) and the source faq_2 esd found "return any item withink 24 days."
## The prompt says "If the question is not about the context, say [no answer]". The model decided that "after a month" wasn't sbout context.
## This is a real bug, and the retrieval eval couldn't have found it. Only the full-pipeline check did.
## Fix the bot. Change the instruction in build_rag_prompt so that the model applies context's rules to the question and refuses only when context is unrelated.
## For example:
## Answer using only the following context.
## If the context has a rule or fact that applies to the question, apply it and answer.
## Only if the context has nothing relevant, say exactly: {NO_ANSWER}

