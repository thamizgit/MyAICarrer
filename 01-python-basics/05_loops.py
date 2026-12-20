reviews = ["Great product!", "Broke in a week", "Okay for the price"]

# for loop
for review in reviews:
    print("Analyzing:", review)

print("All reviews done")

# Repeating set number of times with range
for attempt in range(4):
    print("Attempt", attempt + 1)


# for loop runs once per item. A while loop keeps going as long as a condition stays true
attempts = 0

while attempts < 3:
    attempts += 1
    print(f"Calling the AI model, attempt {attempts}")

    success = attempts == 2      # pretend the 2nd attempt works
    if success:
        print("Got a reply!")
        break

print("Finished")