def analyze_sentiment(sentence):
    positive_words = ["good", "happy", "excellent", "beautiful", "great"]
    negative_words = ["bad", "sad", "poor", "worst", "terrible"]

    words = sentence.lower().split()

    positive = 0
    negative = 0

    for word in words:
        if word in positive_words:
            positive += 1
        elif word in negative_words:
            negative += 1

    if positive > negative:
        return "Positive Sentiment"
    elif negative > positive:
        return "Negative Sentiment"
    else:
        return "Neutral Sentiment"


text = input("Enter a sentence: ")
result = analyze_sentiment(text)

print("Sentiment:", result)