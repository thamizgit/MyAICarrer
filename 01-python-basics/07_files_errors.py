# Reading and writing a file
with open("01-python-basics/review.txt", "w", encoding="utf-8") as file:
    file.write("The battery died after two days.\n")
    file.write("Customer service never replied.\n")

# Reading a file
with open("01-python-basics/review.txt", "r", encoding="utf-8") as file:
    content = file.read()
    
print(content)
print(type(content))

# Reading a file line by line
with open("01-python-basics/review.txt", "r", encoding="utf-8") as f:
    for line in f:
        print("Line:", line.strip())


# Catching errors with try / except
try:
    with open("01-python-basics/missing.txt", "r", encoding="utf-8") as f:
        content = f.read()
    print("File loaded")
except FileNotFoundError:
    print("Could not find the file, using an empty document instead")
    content = ""

print("Program keeps going. Length:", len(content))

#catch different errors in different ways, and use as e to get the error's message:
data = {"reply": "Hello"}

try:
    number = int("abc")
    print(data["answer"])
except ValueError as e:
    print("Not a number:", e)
except KeyError as e:
    print("Missing key:", e)
