#if starts with a comparison.

age = 20

# Comparisons give you True or False
print(age == 20)    # equal to
print(age != 20)    # not equal to
print(age > 18)     # greater than
print(age < 18)     # less than
print(age >= 20)    # greater than or equal to
print(age <= 19)    # less than or equal to

reply = "Positive"
print(reply == "Positive")
print(reply == "positive")

# "in" checks if a substring is in a string
review = "The battery died after two days"
print("battery" in review)
print("screen" in review)

# if statement
sentiment = "negative"
if sentiment == "negative":
    print("I'm sorry to hear that.")
print("Thank you for your feedback.")

# else and elif
score = 72

if score >= 90:
    print("Grade A")
elif score >= 75:
    print("Grade B")
elif score >= 50:
    print("Grade C")
else:
    print("Fail")

# Combining conditions with and, or, not
age = 25
has_ticket = True

if age >= 18 and has_ticket:
    print("You may enter")

if age < 12 or age > 60:
    print("Discount applies")

if not has_ticket:
    print("Please buy a ticket")