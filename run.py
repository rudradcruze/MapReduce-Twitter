from mapreduce import MapReduce
import os

DATASET = "sentiment140.csv"

OUTPUT = "output"

os.makedirs(OUTPUT, exist_ok=True)

mr = MapReduce(DATASET)

print("=" * 60)
print("TWITTER MAPREDUCE ANALYSIS")
print("=" * 60)

####################################
# JOB 1
####################################

word_counts = mr.word_count()

top_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)

with open(f"{OUTPUT}/word_count.txt", "w") as f:

    for word, count in top_words:
        f.write(f"{word}\t{count}\n")

print("\nTop 20 Words\n")

for word, count in top_words[:20]:
    print(word, count)

####################################
# JOB 2
####################################

sentiments = mr.sentiment_count()

print("\nSentiment Distribution\n")

for key, value in sentiments.items():
    print(key, value)

with open(f"{OUTPUT}/sentiment_count.txt", "w") as f:

    for key, value in sentiments.items():
        f.write(f"{key}\t{value}\n")

####################################
# JOB 3
####################################

stopwords = {
    "the",
    "a",
    "an",
    "to",
    "of",
    "is",
    "are",
    "was",
    "were",
    "i",
    "you",
    "he",
    "she",
    "it",
    "they",
    "we",
    "and",
    "or",
    "for",
    "on",
    "in",
    "at",
    "my",
    "your",
    "our",
}

filtered = [(w, c) for w, c in top_words if w not in stopwords and len(w) > 2]

print("\nTop 20 Keywords\n")

for word, count in filtered[:20]:
    print(word, count)

with open(f"{OUTPUT}/top_words.txt", "w") as f:

    for word, count in filtered:
        f.write(f"{word}\t{count}\n")

print("\nCompleted Successfully.")
