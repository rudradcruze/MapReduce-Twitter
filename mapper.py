import re


def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.strip()


def map_word_count(record):
    sentiment = record[0]
    text = clean_text(record[5])

    for word in text.split():
        yield (word, 1)


def map_sentiment(record):
    sentiment = record[0]

    if sentiment == "0":
        yield ("Negative", 1)

    elif sentiment == "4":
        yield ("Positive", 1)
