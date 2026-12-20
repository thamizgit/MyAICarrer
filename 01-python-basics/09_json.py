# When your app talks to an API, everything goes back and forth as JSON, a text format for structured data.

## JSON is text that looks like a dictionary
# {
#   "name": "Priya",
#   "age": 30,
#   "is_premium": true,
#   "tags": ["vip", "early-user"],
#   "manager": null
# }

## Key Differences between JSON and Python dictionaries
##          JSON                   Python
##          true/false          True/False
##          null                None
##          ""                  "" or ''


# built-in library for working with JSON
import json

reply_text = '{"name": "Priya", "age": 30, "is_premium": true, "manager": null}'

#json.loads(text) means "load from string." It turns JSON text into Python lists and dictionaries.
data = json.loads(reply_text)

print(type(reply_text))
print(type(data))
print(data["name"])
print(data["is_premium"])
print(data["manager"])

# The reverse is json.dumps(value), "dump to string," which turns Python data into JSON text:
order = {"item": "laptop", "price": 50000, "in_stock": True, "coupon": None}

text = json.dumps(order)
print(text)
print(type(text))

# indent=2 spreads the output over several lines with indentation, which is much easier to read when you're inspecting a big API response.
print(json.dumps(order, indent=2))


# Saving and loading JSON files
## json module has file versions of the same two functions. 
## They're the same names without the s (load and dump)
##  easy way to remember which is which: s = string. loads and dumps work with strings, while load and dump work with files.
history = [
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello! How can I help?"}
]
with open("01-python-basics/chat.json", "w", encoding="utf-8") as f:
    json.dump(history, f, indent=2)

with open("01-python-basics/chat.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded[-1]["content"])

# Turning a model's reply into data safely
## Sometimes the model's reply is JSON text that's not valid. You need to turn it into a Python dictionary or list safely.

def parse_model_json(reply):
    try:
        return json.loads(reply)
    except json.JSONDecodeError:
        print("Invalid JSON: ", reply[:40]) # show first 40 characters of the invalid JSON
        return None

good = '{"name": "Arun", "order_id": 4821}'
bad = 'Sure! Here is the JSON: {"name": "Arun"}'
result1 = parse_model_json(good)
result2 = parse_model_json(bad)
print(result1)
print(result2)
if result1 is not None:
    print("Order number:", result1["order_id"])