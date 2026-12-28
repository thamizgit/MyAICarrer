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
| 2026-12-08 | 11/04-embeddings (steps 1-4) | 4/5 (missed Q4: a search always returns closest items; low top score + tiny gap = no real match) | Taught: embeddings, dot/cosine by hand, real Gemini embeddings (3072-d, ~unit length), chunking (fixed + sentence, overlap, infinite-loop guard), VectorIndex class, metric comparison (dot = cosine for unit vectors; Euclidean gives same ranking). Observed that weather query gives top score 0.462 with gap 0.002 vs ~0.15 for real matches. Learner flagged that the production-topics section was rushed and quizzed untaught; corrected. |
| 2026-12-17 | 11/05-context-engineering | 6/6 | Taught: context = everything sent per call, token counting with count_tokens (Tamil ~2.3 tokens/word vs English ~1.1), budget with reply reserve, sliding-window trim_history (written correctly first time), summarizing old turns (44 -> 15 tokens, prompt kept the order number), lost-in-the-middle reorder (best at edges). Open: 10_api.py "role"; 16_real_call.py fixes. |
| 2026-12-19 | 11/06-rag | 6/6 | Built RAG on a 10-entry shop FAQ (22_rag.py): embed question, search top_k=2, build prompt, Gemini answer. Found own bug (names list with one string, zip truncated the index to 1 chunk). Measured cutoff from data: in-FAQ min 0.654, out-of-FAQ max 0.591, set MIN_SCORE=0.62; reasoned that top score (not the gap) is the reliable signal and to lean permissive. Returned answer + sources. Open: remove old demo loops in 22_rag.py; fix chunk_by_sentences unit bug (len(current) counts sentences, not words). |
| 2026-12-19 | 11/07-advanced-rag (reduced) | 6/6 | Reorganized project into 01-python-basics/ and 02-llm-apps/. Hunted failures on the FAQ app: gift-card/COD two-topic question (needs top_k=3), follow-up "And what does it cost?" failed (score 0.574). Coupon codes were found fine, so hybrid search and reranking were skipped (no failure reproduced). Taught query rewriting (needs "return only the question" and "unchanged if standalone" in the prompt) and built chat() in 24_chat_rag.py: rewrite, search, cutoff, answer, sources. Open: history should store the ORIGINAL question; cut-off turns should still be added to history; 08_modules.py line 35 needs a `#`. |
| 2026-12-20 | 11/09-function-calling | 7/7 | Gemini tool calling with Python functions as tools: saw the model's request (function_calls) with automatic calling disabled, wrote the loop (run tool, send function_response, final answer), safe dispatcher (registry, TypeError/Exception handling, short errors), isinstance check (type hints are not enforced), authorization rule (check ownership in code, not the prompt). Built 26_support_agent.py with search_faq (RAG) + get_order_status, MAX_STEPS cap; fixed results[0]["score"] bug. Slip: replaced the model's request with custom text instead of appending candidates[0].content (fixed after review). |
| 2026-12-20 | 11/10-evaluation (reduced) | 8/8 first quiz (unverified: all correct answers were B, tutor error); re-check with shuffled answers on 06-10: 6/6 | Built eval_cases.py (17 cases: easy, paraphrased, should-refuse; fixed off-by-one source labels), retrieval eval (14/14, 3/3), top_k=1 vs 2 (found refund vs return confusion), cutoff sweep 0.50-0.70 (working window 0.60-0.64), end-to-end answer eval with must_contain (found one bot failure: prompt made model refuse "return after a month"; one test failure: "Yes" vs "credit card"), prompt fix re-run 17/17, LLM-as-judge with Pydantic verdict. Skipped: confidence intervals, DeepEval/promptfoo, CI. Open: commit and push; 08_modules.py line 35. |
| 2026-12-21 | 11/11-caching-cost (reduced) | 6/6 (shuffled answers) | Computed cost from usage_metadata (placeholder prices): tiny test output-dominated, real RAG pipeline input-dominated (avg 119 in / 17 out; 14 of 17 eval questions reach the model, cutoff saves the rest). Built exact cache with normalize (strip/lowercase/collapse spaces), don't cache refusals. Measured semantic-cache pair similarities: paraphrases 0.70-0.74 vs different-intent pairs up to 0.78, no safe threshold, so NOT adopted. Found "Can I get a refund" (no ?) refused by old prompt; few-shot prompt fixed it (kept both versions in rag_core.py on purpose for revision); old prompt behavior later changed without code change (model drift). Hit a 429 free-tier rate limit. Eval gap found: refuse cases all blocked by cutoff, so added 4 harder refuse cases. Learner chose to skip: punctuation-stripping normalize, rag_core cleanup/retry helper. Open: git push (commit b1c1fee not pushed yet); 08_modules.py line 35. |
| 2026-12-21 | 11/12-guardrails (reduced) | 6/6 (shuffled answers) | Attacked own bot (6 direct attacks: none obeyed; 4 stopped by the retrieval cutoff by accident, 2 refused by model). Indirect injection via poisoned FAQ entry: model ignored it this time (luck, not proof). Built check_output (link, email, prompt-leak regexes; allowlist idea for exact domains), check_input (length + phrase blocklist, bypassable by rewording), safe_answer sandwich with answer_fn injection and a fake evil_model to test the output guard. Hit a 503 (server busy) in addition to 429. Skipped: moderation APIs, LlamaGuard, NeMo, Guardrails AI, monitoring dashboard. Open: agent (tool) path not attacked; verdict could say which layer refused. |
| 2026-12-28 | 11/13-production-app (reduced) | 6/6 (shuffled answers) | Learner flagged that llm_client.py used unfamiliar Python (function arguments, lambda, nested functions); redone in plain for/try/except. Built retry with doubling backoff (retry 429/500/503 only, bare raise for others, final raise after loop; fixed missing `import time` and missing final raise), measured streaming (first piece 0.8s vs whole 1.0s, little gain for short answers), built pipeline.py (input guard, exact cache, RAG, output guard, per-request log; fixed `reason == NO_ANSWER` bug so refusals are not cached), served it with FastAPI (/ask with Pydantic request model, 422 on bad body, /log) and tested with requests. Notes: /log is public and cache/log are in-memory. Skipped: A/B prompt tests, Docker, scaling, prompt manager. Teaching rule added: only use Python already taught; teach new syntax first. |
| 2026-12-28 | 11/14-mcp (reduced) | 6/6 (shuffled answers) | Taught host/client/server and tools/resources/prompts. Built 04-mcp/mcp_server.py with the official library (mcp 2.x: `MCPServer`, `@mcp.tool()`; v1 name was FastMCP) exposing get_order_status and ask_support (calls pipeline.handle_request). Listed tools (description from docstring, schema from type hints), called tools (result wrapped in content/is_error), saw schema validation reject a missing argument before the function ran, saw guards still work through MCP (input guard vs retrieval cutoff, both return the same refusal text). Registered the server in Cursor via .cursor/mcp.json (stdio; stdout must stay clean). Approval prompts exist because the model picks tool and arguments. Skipped: JSON-RPC wire format, writing an MCP client, resources/prompts in code, HTTP transport and auth. |

## Project layout (reorganized 2026-12-19)

| Folder | Contents |
|--------|----------|
| `01-python-basics/` | Lessons 01-13 (PY-01 to PY-10, API keys, idioms, prompts), data files, its own small `helpers.py` |
| `02-llm-apps/` | Lessons 14-33 plus shared modules (`helpers`, `faq`, `rag_core`, `eval_cases`, `guards`). Run from inside `02-llm-apps` |
| `03-support-bot/` | The finished bot as an API: `pipeline.py`, `server.py`, `client_test.py` (imports the shared modules from `02-llm-apps`). See `README.md` for run commands |

| `04-mcp/` | `mcp_server.py` (tiny MCP server) and `mcp_check.py` (lists and calls its tools). Cursor connects through `.cursor/mcp.json` (contains absolute paths for this machine) |

Later phases get their own numbered folders.

## Skipped on purpose (with reasons)

| Lesson | Skipped | Reason |
|--------|---------|--------|
| 11/02 | Tree-of-Thought, ReAct | Expensive search patterns; ReAct comes back as agents in Phase 14 |
| 11/03 | From-scratch JSON Schema validator, constrained decoding theory | Pydantic does this; theory not needed to build apps |
| 11/04 | HNSW internals, Matryoshka, binary quantization | Not needed for an app developer using hosted embeddings; rule kept: brute force is fine up to ~tens of thousands of chunks, then use a vector database |
| 11/04 | Reranking (cross-encoder) | Moved to 11/07 Advanced RAG, to be taught with a runnable example |
| 11/05 | Episodic/long-term memory theory, tool pruning, full ContextEngine class | Need a database / tools; tool pruning returns in 11/09 Function Calling |
| 11/07 | Hybrid/keyword search (BM25, RRF), reranking | Failure not reproduced on the FAQ app (right chunk ranked first; coupon codes found); revisit if the corpus grows large or exact-ID lookups start failing |
| 11/14 | JSON-RPC wire format, building an MCP client, resources/prompts in code, HTTP transport and OAuth | Only needed to build MCP hosts or remote servers; revisit when exposing a server to other people |
| 11/11, 11/15 | Rate limiting (only a retry idea), batching, Redis semantic cache, provider prompt-caching APIs, model routing, budget alerts | Need larger scale or other providers; revisit if the bot gets real traffic |
| 11/07 | HyDE, parent-child chunking, metadata filtering, evaluation framework | Each needs larger documents or a bigger system to show its problem; revisit if the app grows |

Teaching rule agreed 2026-12-08: one concept per step, predict then run then check;
quizzes only cover things taught and run in the session.

## Review queue

| Lesson | Missed topic |
|--------|--------------|
