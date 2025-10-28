import numpy as np

# Words in our sentence
words = ["Christine", "went", "to", "the", "market", "because", "she", "was", "hungry"]

# Let's say we're trying to understand the word "she"
query_word = "she"

# Step 1: Create simple numeric representations (embeddings)
# In real transformers, these come from training. We'll just use random numbers.
np.random.seed(0)
embeddings = {word: np.random.rand(3) for word in words}

# Step 2: Compute "attention scores" between 'she' and all other words
def attention_scores(query, embeddings):
    q_vec = embeddings[query]
    scores = {}
    for word, vec in embeddings.items():
        # dot product = similarity measure
        score = np.dot(q_vec, vec)
        scores[word] = score
    return scores

scores = attention_scores(query_word, embeddings)

# Step 3: Normalize scores using softmax (so they add up to 1)
def softmax(x):
    e_x = np.exp(x - np.max(x))
    return e_x / e_x.sum()

values = np.array(list(scores.values()))
attention = softmax(values)

# Step 4: Print attention focus
print(f"\n🔍 Attention for '{query_word}':\n")
for word, weight in zip(scores.keys(), attention):
    bar = "█" * int(weight * 40)
    print(f"{word:10s} | {bar} ({weight:.2f})")

