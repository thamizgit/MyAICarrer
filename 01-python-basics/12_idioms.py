# Variable is a name that points at an object
weights = [0.5, -1.2, 3.0]
## alias = weights doesn't make a second list. It gives the same list a second name. 
## So changing it through alias changes what weights shows.
alias = weights
alias[2] = 0.0
## list(weights) makes a real copy.
independent = list(weights)
independent[1] = 0.0
print(weights, independent)

## Strings and numbers can't be changed in place, so this never bites you with them
## List and Dictionaries are mutable, so this bites you all the time.

# A comprehension builds a list in one line, replacing a loop plus append
scores = [100, 90, 85, 95, 50]
## [what to produce for item in list if condition]
high = [s for s in scores if s > 60]
## An if/else at the front chooses between two values for every item.
labels = ["pass" if s > 60 else "fail" for s in scores]

doubled = [s * 2 for s in scores]
print(high)
print(labels)
print(doubled)

## Dictionaries have the same trick
messages = [{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello"}]
content = [m["content"] for m in messages if m["role"] == "user"]
print(content)


# Mutable default trap

## Python creates a default value once, when it reads the def line, not on each call.
## So bucket=[] is one list shared by every call that doesn't pass its own.
def add_bad(item, bucket = []):
    bucket.append(item)
    return bucket

## The None pattern creates a fresh list inside the function every time
## Rule: never use a list or dict as a default. Use None and create it inside.
def add_good(item, bucket = None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

add_bad("a")
print(add_bad("b"))
add_good("a")
print(add_good("b"))

# Dataclasses and type hints 

## Dataclasses - Instead of passing loose dictionaries around, you can define a named shape for your data

from dataclasses import dataclass

## @dataclass writes the boring parts for you: the constructor, a readable print, and == comparison.
@dataclass
class Message:
## role: str is a type hint. It's a label for humans and tools. 
## Python doesn't enforce it: Message(5, 6) would run without an error.
    role: str
    content: str

m1 = Message("user", "Hi")
print(m1)
## you read fields with a dot, m1.role, instead of m1["role"]
print(m1.role, m1.content)

## your file crashes on m1.rol with AttributeError.
##print(m1.rol)
m1.content = "Hello"
print(m1 == Message("user", "Hello"))

## msg: Message and -> str say "takes a Message, returns a string".
## Cursor uses these for better autocomplete and warnings.
def describe(msg: Message) -> str:
    return f"{msg.role} said: {msg.content}"

print(describe(m1))


# Main Guard

## When you run a file directly (python file.py), Python sets __name__ to "__main__", so main() runs.
## When another file imports it, __name__ is the module name instead, so main() doesn't run.

## Refer to the guard_demo.py and test_file.py for the implementation.



# Quiz

# Q1. What does this print?
# a = [1, 2]
# b = a
# b.append(3)
# print(a)
# A) [1, 2]
# B) [1, 2, 3]
# C) [3]
# D) An error

# Q2. What does [x * 10 for x in [1, 2, 3] if x != 2] produce?
# A) [10, 20, 30]
# B) [10, 30]
# C) [1, 3]
# D) [20]

# Q3. Why is def chat(text, history=[]) risky?
# A) It's a syntax error
# B) The default list is created once and shared across calls, so conversations can leak into each other
# C) Lists can't be default values in Python
# D) It makes the function slower

# Q4. What do type hints like role: str do at runtime?
# A) Raise an error if you pass the wrong type
# B) Convert the value to a string
# C) Nothing, they're documentation for people and tools
# D) Make the code faster

# Q5. What does the if __name__ == "__main__": guard do?
# A) Runs the code only when the file is run directly, not when it's imported
# B) Makes the file run twice
# C) Hides the file from other modules
# D) Checks the Python version