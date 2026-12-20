import math
# Imagine a customer sending this message: "My payment didn't go through."
## You want to find similar complaints from previous customers.
## But your old tickets contains: "Transaction was declined", "card payment was rejected", "payment failed"
## The problem is that the words are different, but the meaning is almost the same.
## Normal keyword search looks for matching words. Embeddings look for matching meaning.

# Embedding is a list of numbers (a vector) that represent the meaning of a piece of text.
## A model turns each text into, say 3072 numbers. You don't need to understand all 3,072 numbers. You just compare them.
## Texts with similar meaning get vectors that point in similar directions.

# Vector is simply a list of numbers. For instance, we can say [1, 2, 3] is a vector.
a = [1, 2]
b = [2, 4]
c = [2, -1]

# Dot product of two vectors is multiplying matching positions and summing them up.
## For instance, the dot product of [1, 2, 3] and [4, 5, 6] is 1*4 + 2*5 + 3*6 = 4 + 10 + 18 = 32.
def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) # zip(a, b) pairs up items at the same position in a and b

# Length of a vector means how long the vector is mathematically.
## Formula is 1. Square each number in the vector. 2. Sum them up. 3. Take the square root.
## For instance, the length of [1, 2, 3] is sqrt(1^2 + 2^2 + 3^2) = sqrt(1 + 4 + 9) = sqrt(14) = 3.74.
def length(a):
    return math.sqrt(sum(x*x for x in a))

# Cosine Simalirity measures the angle between two vectors. It helps us compare the similarity of two vectors.
## Imagine two vectors as arrows pointing in different directions. The cosine similarity is the cosine of the angle between the two vectors.
## Formula is dot product of two vectors divided by the product of the lengths of the two vectors. (a dot b / (length(a) * length(b))) 
def cosine_similarity(a,b):
    return dot(a,b) / (length(a) * length(b))

# Consolidating all with a example
## Sentence A: "My payment didn't go through." Sentence B: "Transaction was declined."
## Sentence A and B don't share same words, but they mean the same thing.
## An embedding model turns each sentences into a vector of numbers. (Let's say, vectorA for Sentence A and vectorB for Sentence B)
## vectorA = [2,4] and vectorB = [4,8] !! These numbers are just illustrative, not actual model-generated embeddings.
## Think of each vector as an arrow pointing in a specific direction.
## Cosine similarity doesn't care how long the arrows are. It cares about the angle between them.
## For our example, the cosine similarity is 1, which means the two vectors are in the same direction.
## If the cosine similarity is 0, the two vectors have no directional similarity.
## If the cosine similarity is -1, the two vectors are in the opposite direction.

# how does this help find relationships between sentences?
## Imagine a customer sends a new message: "Payment declined." and we compare it to the old messages using the cosine similarity of user's message and old messages.
## "Payment declined" and "My card was declined" has cosine similarity of 0.95
## "Payment declined" and "I cannot complete checkout" has cosine similarity of 0.85
## "Payment declined" and "What is the delivery status?" has cosine similarity of 0.15
## This is how model find the messages with the highest cosine similarity.


print(dot(a,b), dot(a,c)) # b is exactly a doubled, so it points the same way 
print(round(cosine_similarity(a,b), 3), round(cosine_similarity(a,c), 3))
