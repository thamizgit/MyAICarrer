# Two Tools, the model picks
## Now we'll give the model two tools: search_faq (your RAG) for policy questions and get_order_status for order details.
## That means handling several tool calls in one turn, and a loop with a safety cap, because the model may keep calling tools.

from google.genai import types
from helpers import client, embed, index_documents
from faq import faq, names

CHAT_MODEL = "gemini-3.5-flash-lite"
MIN_SCORE = 0.62
MAX_STEPS = 4

index = index_documents(faq, names)
ORDERS = {"4821": {"status": "shipped", "eta": "Friday"}}

def search_faq(query: str) -> str:
    """Search the shop's FAQ for policies on shipping, returns, refunds, payments, cancellation, gift cards and support hours."""
    embbeded_question = embed(query)[0]
    results = index.search(embbeded_question, top_k=2)
    if(results[0]['score'] < MIN_SCORE):
        return {"error": "No relevant information found"}
    return {"passages": [result['text'] for result in results]}

def get_order_status(order_id: str) -> dict:
    """Look up the status and expected delivery day of an order by its order number."""
    if not isinstance(order_id, str):
        return {"error": "order_id must be a string"}
    return ORDERS.get(order_id, {"error": "order not found"})

TOOLS = {
    "search_faq": search_faq,
    "get_order_status": get_order_status
}

config = types.GenerateContentConfig(
    system_instruction=(
        "You are a support assistant for an online shop. "
        "For shop policies, call search_faq. For order questions, call get_order_status. "
        "Answer only from tool results. If the tools find nothing, say you don't know."
    ),
    tools=list(TOOLS.values()),
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
)

def run_tool(name, args):
    if name not in TOOLS:
        return {"error": f"Unknown tool: {name}"}
    try:
        return TOOLS[name](**args)
    except TypeError as e:
        print(e)
        return {"error": f"Bad arguments"}
    except Exception as e:
        print(e)
        return {"error": f"Tool failed"}

def ask(question):
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=question)])]

    for step in range(MAX_STEPS):
        response = client.models.generate_content(model=CHAT_MODEL, contents=contents, config=config)
        if not response.function_calls:
            return response.text
        
        contents.append(response.candidates[0].content)
        parts = []
        for call in response.function_calls:
            print(" tool:", call.name, dict(call.args))
            result = run_tool(call.name, dict(call.args))
            parts.append(types.Part.from_function_response(name=call.name, response={"result": result}))
        contents.append(types.Content(role="user", parts=parts))
    return "Sorry, I could not complete that."

for q in ["What is your return policy?",
          "Where is order 4821, and can I return it when it arrives?",
          "What's the weather in Tokyo?"]:
    print("Q:", q)
    print("A:", ask(q))
    print()

#  Quiz

# Q1. When the model "calls a function", what actually happens?

# A) The model runs your Python function itself
# B) The model returns a structured request with a function name and arguments, and your code decides whether to run it
# C) The API key runs it
# D) The function runs on Google's servers

# Q2. Why did we pass automatic_function_calling ... disable=True in this lesson?

# A) The feature doesn't work
# B) So we could see the model's request and run the loop ourselves, which shows how it works and lets us add checks
# C) It makes the model faster
# D) It's required by the API

# Q4. run_tool("get_order_status", {"order_id": 4821}) returned "order not found" even though order "4821" exists. Why?

# A) The ORDERS dict was empty
# B) Type hints like order_id: str aren't enforced by Python, so the int never matched the string key and nothing crashed
# C) The model blocked it
# D) JSON converts all ints to strings

# Q5. Why does the run_tool dispatcher check the tool name against the TOOLS dict and catch exceptions, then return only a short error?

# A) Models never make mistakes
# B) The name and arguments are model-written text that a user can influence, so you allow only known tools, and exception details can leak internals into the conversation
# C) It makes the answers longer
# D) Python requires it

# Q6. Why is MAX_STEPS in the ask loop?

# A) To make the answers longer
# B) To stop a loop where the model keeps calling tools (for example after repeated failures) from running forever and costing money
# C) To count how many words are in the answer
# D) The API requires it

# Q7. A customer asks "where is order 4822?", and 4822 belongs to someone else. Where should the "is this your order?" check live?

# A) In the system prompt, telling the model not to share other people's orders
# B) In your tool code, which checks the logged-in customer owns the order, because a prompt rule can be talked around
# C) Nowhere, the model handles it
# D) In the FAQ