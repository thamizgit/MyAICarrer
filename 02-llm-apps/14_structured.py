# A model returns a string, but your app needs data.
## For example, "The sony headphones cost $348 and are in stock" is correct but useless to an inventory system.
## Inventory system needs data like: {"Product": "Sony WH-1000XM5", "price": 348.0, "in_stock": true}

## Four Levels of Reliability
## 1. Prompt Based ("Respond in JSON") --> about 90%. Can include code fences, preambles or break the syntax.
## 2. JSON mode (API guarentees valid JSON) --> Parses, but types and keys may be wrong.
## 3. Schema mode (API guarentees JSON that matches your schema) --> Right keys and types
## 4. Constrained decoding (Decoder blocks invalid tokens as it generates) --> What schema mode uses under the hood.
## In practice, you'll use schema mode from OpenAI, Anthropic or Gemini, or tool/function calling

## Even a perfect schema doesn't catch wrong values.
## If text says $348 and the model returns {"price": 299.99}, it's valid but wrong.
## Validation checks the shape, not the truth.

## Schema is a contract. JSON Schema describes the shape you require:
# {
#   "type": "object",
#   "properties": {
#     "product":  { "type": "string" },
#     "price":    { "type": "number", "minimum": 0 },
#     "in_stock": { "type": "boolean" }
#   },
#   "required": ["product", "price", "in_stock"]
# }

## You don't need to write the schema by hand in Python.
## You define a Pydantic class, a dataclass-like class, but one that checks and converts the data:

## Install pydantic with venv active:
## pip install pydantic
## pip freeze > requirements.txt

from pydantic import BaseModel, ValidationError
import json

class Product(BaseModel):
    product: str
    price: float
    in_stock: bool

good = '{"product": "Sony WH-1000XM5", "price": 348, "in_stock": true}'
missing = '{"product": "Sony WH-1000XM5", "price": 348}'
wrong_type = '{"product": "Sony", "price": "cheap", "in_stock": true}'
not_json = 'Sure! Here is the JSON: {"product": "Sony"}'

for text in [good, missing, wrong_type, not_json]:
    try:
        item = Product.model_validate_json(text)
        print("OK:", item, "| price type:", type(item.price).__name__)
    except ValidationError as e:
        print("REJECTED:", [err["msg"] for err in e.errors()])

print(json.dumps(Product.model_json_schema(), indent=2))


# Retry Feedback
## When validation fails, you don't just give up or try again blindly.
## You send the model the error message, so it can fix its own mistake.

def ask_model_fake(prompt, attempt):
    # pretend model: bad on the first try, good once it sees an error
    if attempt == 1:
        return '{"product": "Sony", "price": "cheap", "in_stock": true}'
    return '{"product": "Sony", "price": 348, "in_stock": true}'

def extract_product(text, max_attempts=3):
    prompt = f"Extract product info as JSON from: {text}"
    for attempt in range(1, max_attempts + 1):
        reply = ask_model_fake(prompt, attempt)
        try:
            return Product.model_validate_json(reply)
        except ValidationError as e:
            problems = [err["msg"] for err in e.errors()]
            print(f"Attempt {attempt} rejected: {problems}")
            prompt = f"{prompt}\n\nYour last reply was invalid: {problems}. Fix it. JSON only."
    return None
result = extract_product("Sony headphones, 348 dollars, in stock")
print(result)


# Quiz

# Q1. What does "JSON mode" guarantee, compared with "schema mode"?
# A) JSON mode guarantees the output matches your schema
# B) JSON mode guarantees valid JSON, but not that keys and types match; schema mode guarantees the schema
# C) They are identical
# D) JSON mode guarantees the values are true

# Q2. The model returns {"price": 299.99} but the source text says $348, and the schema says price is a number. What happens?
# A) Validation catches it
# B) Validation passes, because the shape is right, but the value is wrong
# C) The API raises an error
# D) The model fixes it automatically

# Q3. What's the main benefit of sending the validation error back to the model on a retry?
# A) It makes the call cheaper
# B) The model can see what was wrong and fix it
# C) It avoids needing a schema
# D) It increases temperature

# Q4. Which exception does Pydantic raise when model output doesn't match your class?
# A) KeyError
# B) ValidationError
# C) IndexError
# D) HTTPError
