from transformers import pipeline

#load a sentiment analysis pipeline

classifier = pipeline("Sentiment analysis")
result = classifier("I love narrrative game set in Africa")
print(result)