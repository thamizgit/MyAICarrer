#list is an ordered collection, written with square brackets and commas between items:
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(len(fruits))

#Python counts from 0, not 1. The first item is [0], the second is [1], and so on. 
#Negative numbers count from the end, so [-1] is always the last item. 
print(fruits[0])
print(fruits[1])
print(fruits[-1])

#list methods
#.append() does change the list itself, so you don't write fruits = fruits.append(...). 
#Strings can't be changed after they're created, but lists can.
fruits.append("orange")
print(fruits)


# Dictionary - A list finds things by position. A dictionary finds things by name. 
# It's written with curly braces and holds key: value pairs:
customer = {
    "name": "John Doe",
    "age": 30,
    "email": "john.doe@example.com",
    "city": "New York"
}
print(customer["name"])
print(customer["age"])

# Dictionaries can be changed, just like lists. 
# Assigning to a key updates it if the key exists, or adds it if it doesn't:
customer["age"] = 31
customer["address"] = "123 Main St, Anytown, USA"
print(customer)

# list of dictionaries.
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "Paris."}
]
messages.append({"role": "user", "content": "And of Japan?"})
print(len(messages))

print(messages[1]["content"])
print(messages[-1]["role"])
#KeyError: 'text'
#print(messages[0]["text"])

# When a key might not be there, use .get(), which returns None
print(messages[0].get("text"))
# second value you give .get() is a fallback to use if the key isn't found.
print(messages[0].get("text", "missing"))