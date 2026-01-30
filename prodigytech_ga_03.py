# Task 03 – Text Generation using Markov Chains
# ProDigy Infotech Internship

import re
import random
from collections import defaultdict

# -----------------------------
# Training text
# -----------------------------
text = """
Artificial intelligence is transforming the world.
Artificial intelligence helps machines learn from data.
Machines learn patterns from data and make predictions.
"""

# -----------------------------
# Preprocess text
# -----------------------------
def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text.split()

words = preprocess(text)

# -----------------------------
# Build Bigram Markov Chain
# -----------------------------
bigram_chain = defaultdict(list)

for i in range(len(words) - 1):
    bigram_chain[words[i]].append(words[i + 1])

# -----------------------------
# Build Trigram Markov Chain
# -----------------------------
trigram_chain = defaultdict(list)

for i in range(len(words) - 2):
    key = (words[i], words[i + 1])
    trigram_chain[key].append(words[i + 2])

# -----------------------------
# Generate text (Bigram)
# -----------------------------
def generate_bigram(chain, start_word, length=15):
    result = [start_word]
    current = start_word

    for _ in range(length - 1):
        next_words = chain.get(current)
        if not next_words:
            break
        current = random.choice(next_words)
        result.append(current)

    return " ".join(result)

# -----------------------------
# Generate text (Trigram)
# -----------------------------
def generate_trigram(chain, start_words, length=15):
    w1, w2 = start_words
    result = [w1, w2]

    for _ in range(length - 2):
        next_words = chain.get((w1, w2))
        if not next_words:
            break
        w3 = random.choice(next_words)
        result.append(w3)
        w1, w2 = w2, w3

    return " ".join(result)

# -----------------------------
# Run
# -----------------------------
print("Bigram Output:")
print(generate_bigram(bigram_chain, "artificial"))

print("\nTrigram Output:")
print(generate_trigram(trigram_chain, ("artificial", "intelligence")))

OUTPUT: artificial intelligence helps machines learn patterns from data and make predictions

Note: Output may vary between runs due to probabilistic sampling in the Markov Chain.
