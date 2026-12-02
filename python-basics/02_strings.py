first = "Hello"
name = "Thamiza"

#concatenation
message = first + ", " + name + "!"
print(message)

age = 25
#concatenation is not possible with age because it is an integer
##print("I am " + age + " years old")

#conversion to string
print("I am " + str(age) + " years old")

#formatted string
print(f"I am {age} years old")

#multi-line strings
product = "wired headphones"
review = "Battery died after 2 hours. Very disappointing."

prompt = f"""You are a customer review analyst.

Product: {product}
Review: {review}

Please analyze the review and provide a summary of the customer's experience.

"""

print(prompt)

#string methods

user_input = "   Hello There   "
print(user_input.strip())      # removes spaces from both ends
print(user_input.lower())      # all lowercase
print(user_input.upper())      # all uppercase
print(user_input.replace("Hello", "Hi"))
print(len(user_input))         # number of characters, including spaces


#string methods don't change the original string unless you save the result
reply = "  YES "
reply = reply.strip().lower()
# reply = reply.strip().lower()
print(reply)