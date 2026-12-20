#Define and call
def greet():
    print("Hello!")
    print("Welcome to the app.")

greet()
greet()

#Parameters are variables that go inside the function. 
def greet(name):
    print(f"Hello, {name}!")

greet("Thamiza")
greet("Priya")

#return statements give values back to the code that called the function.
def add_return(a, b):
    return a + b

result = add_return(2, 3)
print(result * 10)

#Default parameters are like optional extras. If you don't give them, they're friendly.
def build_prompt(text, tone="friendly"):
    return f"Rewrite this in a {tone} tone:\n{text}"

print(build_prompt("Your order is late."))
print(build_prompt("Your order is late.", "formal"))

