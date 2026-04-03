from textblob import TextBlob

sentences = [
    "AI is making life easier",
    "AI will take away jobs",
    "I love using AI tools",
    "AI is dangerous for humans"
]

for sentence in sentences:
    analysis = TextBlob(sentence)
    if analysis.sentiment.polarity > 0:
        print(sentence, "-> Positive")
    elif analysis.sentiment.polarity < 0:
        print(sentence, "-> Negative")
    else:
        print(sentence, "-> Neutral")