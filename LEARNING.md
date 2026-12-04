# Learning Plan

## Mission

Learn Python from zero, then use existing AI models (OpenAI, Claude, Gemini)
through their APIs to build AI features into applications. Not interested in
creating or training models.

## Placement

- Date: 2026-11-25
- Quiz score: 1/10 (Math 0/2, Classical ML 1/2, Deep Learning 0/2,
  NLP & Transformers 0/2, Applied AI 0/2)
- Python experience: none
- Path type: custom application-developer track (~65 hours)

## Plan

| Step | Phase | Name | Status | Lessons | Est. Hours |
|------|-------|------|--------|---------|------------|
| 1 | PY | Python Basics (tutor-led, outside course) | Done | PY-01 to PY-10 | 25 |
| 2 | 0 | Setup & Tooling | Do | 01, 02, 04, 06, 08, 10, 12, 13 | 10 |
| 3 | 11 | LLM Engineering | Do | 01-07, 09-15 (skip 08 fine-tuning) | 15.5 |
| 4 | 13 | Tools & Protocols | Do | 01-07, 21 | 8.5 |
| 4 | 14 | Agent Engineering | Do | 01, 06, 12, 16, 26, 27 | 6.5 |
| - | 1-10, 12, 15-19 | Model building, training, research | Skip | - | -- |

Later, optional reading from Phase 10: 01 (tokenizers), 11 (quantization),
14 (open models overview).

### Python Basics lessons (Step 1)

| # | Topic |
|---|-------|
| PY-01 | Running Python, `print`, variables and data types |
| PY-02 | Strings and f-strings |
| PY-03 | Lists and dictionaries |
| PY-04 | `if` statements and comparisons |
| PY-05 | Loops (`for`, `while`) |
| PY-06 | Functions |
| PY-07 | Files and error handling (`try`/`except`) |
| PY-08 | Modules, `pip` and virtual environments |
| PY-09 | JSON |
| PY-10 | HTTP requests and calling an API |

## Progress log

| Date | Lesson | Score | Note |
|------|--------|-------|------|
| 2026-11-28 | PY/PY-01 | 3/3 | Solid on quotes vs variable names and data types; correctly called NameError a runtime error. Course repo cloned at ../ai-engineering-from-scratch. |
| 2026-11-28 | PY/PY-02 | 4/4 | Mid-lesson slips: predicted str + int would work (TypeError), and that `answer.strip()` changes the string in place (strings are immutable). Both corrected; got them right on the quiz. Writes own comments in code. |
| 2026-11-28 | PY/PY-03 | 4/4 | All predictions right: zero-based indexing, negative index, IndexError, KeyError, nested messages[-1]["content"]. Introduced .get() for missing keys. |
| 2026-11-28 | PY/PY-04 | 3/4 | Missed Q4: thought an unindented line after `if` would still run (it's an IndentationError). Strong on = vs ==, elif order, and/or, and why an `else` fallback catches unexpected model replies. Typed 04_if.py afterwards. |
| 2026-11-28 | PY/PY-05 | 4/4 | Strong on for/range/indentation, counter pattern, infinite loops. Mid-lesson slip: left out the lines that run right before `break` and after the loop ("Got a reply!", "Finished"). Typed only Steps 1-2 of 05_loops.py. |
| 2026-11-28 | PY/PY-06 | 4/4 | Mid-lesson: predicted "nothing prints" for result = add_print(...) and missed that the inner print shows 5 before result prints None. Corrected; spotted the print-vs-return bug from a NoneType error on the quiz. Strong on default params, return ending a function early, and functions inside loops. |
| 2026-11-28 | PY/PY-07 | 4/4 | Mid-lesson slips: thought `print(e)` shows the error's type name (it shows the message), and predicted the loop would continue after `break` (second time `break` has tripped them; got it right on the quiz). Strong on w/r/a modes, try/except flow, catching specific errors. Recheck `break` in the warm-up. |
| 2026-11-28 | PY/PY-08 | 4/4 | Created .venv in AI-python, installed requests, generated requirements.txt. Asked why pip list shows extra packages (dependencies); learned how to read `pip show`. Strong on import styles, naming clashes with module names, and the venv-not-activated ModuleNotFoundError. |
| 2026-11-28 | PY/PY-09 | 4/4 | Strong on loads/dumps/load/dump, true/null conversion, JSONDecodeError. Recurring pattern (PY-05, PY-06, PY-09): when tracing output, skips some print lines (here print(result1)/print(result2)). Encourage tracing line by line. Learned that a Python dict prints with single quotes, unlike JSON. |
| 2026-11-28 | PY/PY-10 | 4/4 | Made real GET and POST requests; predicted the 404 then KeyError chain. First function written from scratch (send_prompt): fixed a missing-comma SyntaxError and a missing ["json"] key, and on their own added `except KeyError` after working out that it isn't a RequestException. Still open: message lacks "role": "user". Python Basics complete. |
| 2026-12-02 | 0/04-apis-and-keys | 3/3 | Set up .env + .gitignore + python-dotenv, script loads key (fake) correctly. Understood os.environ[] vs .get(), 401 vs raise_for_status, SDK vs requests. No real API key yet (plan: free Gemini tier at Phase 11). |
| 2026-12-02 | 0/13-python-for-ai-engineering | 5/5 | Taught a selected subset (aliasing/deepcopy, comprehensions, mutable defaults, dataclasses + type hints, main guard); skipped NumPy/speed/vector-math. Slips: skipped print lines again (3rd+ time, trace line by line); missed shallow-vs-deep copy nuance until told. Hit AttributeError on dataclass typo. |
| 2026-12-03 | 11/01-prompt-engineering | 4/4 | Wrote build_review_prompt (role, one-word format, negative + conditional constraints, non-leaking example). Forgot print() on a returned value (return-vs-print again). Q4 (prompt injection) was quizzed before being taught; tutor error, explained afterwards. Pushed repo to github.com/thamizgit/MyAICarrer. Open: 10_api.py needs "role": "user"; add "unclear" to the prompt's output word list. |
| 2026-12-04 | 11/02-few-shot-cot | 4/4 | Taught few-shot, CoT, self-consistency (skipped Tree-of-Thought and ReAct, Phase 14). Wired format_examples into prompt, wrote extract_answer and a Counter vote. Good cost reasoning on when CoT isn't worth it. Open: add "unclear" to the instruction line; skip None before voting; 10_api.py "role". |
| 2026-12-05 | 11/03-structured-outputs | 4/4 | Taught the structured-output spectrum, JSON Schema, Pydantic validation, retry-with-error-feedback loop (skipped from-scratch validator and constrained-decoding theory). Installed pydantic. Slip: no success print, so the accepted case was invisible (silent-success pattern again). Good reasoning on max_attempts and fallback. |
| 2026-12-05 | 11 (practice) | n/a | Set up free Gemini key in .env, listed models, hit a 404 on a deprecated model (use gemini-3.5-flash-lite), made first real call, built classify_review with API-error handling, label validation, status tuple, and delimiter-based injection defence. Correctly reasoned that the model, not validation, resisted the sneaky injection. To fix: move ask_model out of the __main__ guard, use an ordered LABELS list, typo "api_errror", remove demo code. |

## Review queue

| Lesson | Missed topic |
|--------|--------------|
