# Caching and Cost

## 1. Count the cost of one call: Prices are per token, input and output priced separately. 
## Using your own token counts, you'll calculate what one support-bot turn costs and what 10,000 turns cost.
## 2. Exact cache: The same question asked twice returns the stored answer, with no model call.
## Simple and a big saving on repeated questions.
## 3. Semantic cache: "Is shipping free?" and "Do I pay for delivery?" counts as same question. 
## This reuses your embeddings, and your cutoff idea applies to it.
## 4. Model routing and cost tracking: Use a small model for easy questions and a bigger one only when needed, and log the cost per call.

# Cost of one call
## A call's cost is input_tokens * input_price + output_tokens * output_price
## The long RAG prompt (context + question) is input and the short answer is the output.
## Output tokens are usually cost several times more per token, but you send far more input.

from helpers import index_documents, client
from faq import faq, names
from rag_core import answer_question, CHAT_MODEL
from google.genai import types

PRICE_PER_1M_INPUT = 0.10     # dollars per 1 million input tokens
PRICE_PER_1M_OUTPUT = 0.40    # dollars per 1 million output tokens

def cost_of_call(input_tokens, output_tokens):
    return (input_tokens / 1000000) * PRICE_PER_1M_INPUT + (output_tokens / 1000000) * PRICE_PER_1M_OUTPUT

# Call the model once with a real RAG-style prompt and read the usage:
response = client.models.generate_content(
    model=CHAT_MODEL,
    contents="Answer using this context: Refunds are issued to the original payment method within 10 days. Question: How long do refunds take?",
    config=types.GenerateContentConfig(temperature=0.0, max_output_tokens=200)
)

usage = response.usage_metadata
input_tokens = usage.prompt_token_count
output_tokens = usage.candidates_token_count
cost = cost_of_call(input_tokens, output_tokens)
print("input tokens:  ", input_tokens)
print("output tokens:", output_tokens)


# Cost of 10,000 calls
## A chatbot needs 10,000 turns to cover a typical support session.
## Using the same model, you can calculate the cost of 10,000 turns:
cost_per_turn = cost_of_call(input_tokens, output_tokens)
total_cost = cost_per_turn * 10000
print(f"Cost of one turn: ${cost_per_turn:.8f}")
print(f"Cost of 10,000 turns: ${total_cost:.4f}")

## Output cost is bigger part (65%), though output is smaller token count. With these placeholder prices, output token costs 4 times an input token.
## The answer was only 13 tokens, but it cost more than 28-token prompt. For long answers, the gap grows.
## Which is why limiting the output length (max_output_tokens) is the cheapest cost control.

# Cost of the real pipeline
## Test prompt was tiny, 28 tokens. Your real RAG prompt includes two FAQ chunks and instructions, so it's longer.
## Also, 3 of your 17 real cases never reach the model, because the cutoff stops them. The cutoff doesn't only improve answers. It saves money too.

## Lets measure the real pipeline instead of guessing.
## In rag_core.py, we added a module-level list at top: usage_log = [], record the usage in answer_question right after model response.
from eval_cases import cases
from rag_core import usage_log

index = index_documents(faq, names)
for case in cases:
    answer_question(case["question"], index)

log = usage_log

total_model_calls = len(log)
print(f"Calls made: {total_model_calls} / {len(cases)}")

## Total input and output tokens:
total_input = sum(t[0] for t in log)
avg_input = total_input / total_model_calls
total_output = sum(t[1] for t in log)
avg_output = total_output / total_model_calls

print(f"Average input tokens: {avg_input:.2f}")
print(f"Average output tokens: {avg_output:.2f}")

print(f"Total input tokens: {total_input:.2f}")
print(f"Total output tokens: {total_output:.2f}")

cost_of_input = cost_of_call(total_input, 0)
cost_of_output = cost_of_call(0, total_output)

print(f"Total Cost of input: ${cost_of_input:.4f}")
print(f"Total Cost of output: ${cost_of_output:.4f}")

## Cost of the real pipeline:
real_cost = cost_of_call(total_input, total_output)
print(f"Cost of the real pipeline: ${real_cost:.4f}")

## The split now flipped compared with our previous tiny test. There output was 65% of cost. In you real RAG pipeline, input is about 63%, because every call carries two FAQ chunks plus instructions.
## In RAG, most of your spend is the retrieved context you send. That's why top_k, chunk size and the cut off are cost controls, and not just quality settings.

## The average numbers are also the ones to track. A single call's cost tells you nothing about the monthly bill.

