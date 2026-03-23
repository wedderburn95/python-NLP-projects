import pandas as pd
import numpy as np
import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import transformers
from transformers import pipeline
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn import metrics
from itertools import chain
from nltk import NaiveBayesClassifier

data = pd.read_csv("book_reviews_sample.csv") # the data should be in the same folder as your notebook
#print(data.head)
#This shows the Index, Text and the raiting of the twxt
#print(data.info())

print(data['reviewText'][0])

#Clean Data
# Lowercase
data['reviewText_clean'] = data['reviewText'].str.lower()

# remove punctuation
data['reviewText_clean'] = data.apply(lambda x: re.sub(r"([^\w\s])", "", x['reviewText_clean']), axis=1)

print(data.head())

#Rule-based sentiment with VADER
vader_sentiment = SentimentIntensityAnalyzer() # vader is rule base sentiment analysis method. VADER comes with a predefined sentiment lexicon (definitions), it has everything it needs to analyze text, that's why we only use ()

data['vader_sentiment_score'] = data['reviewText_clean'].apply(lambda review: vader_sentiment.polarity_score(review)['compund'])

# create labels
bins = [-1, -0.1, 0.1, 1] #The bins parameter defines the numerical boundaries of those ranges.

names = ['negative', 'neutral', 'positive']

data['vader_sentiment_label'] = pd.cut(data['vader_sentiment_score'], bins, labels=names) #So in our example, PD looks at every sentiment score. Figures out which interval or bin it falls into and then assigns it the label negative, neutral, or positive that corresponds to that range. After running this, our dataset will have a new column that neatly classifies each review as negative, neutral, or positive, making the results much easier to interpret than raw numbers.

print(data['vader_sentiment_label'].value_counts().plot.bar())

#Pre-trained Transformer Model
transformer_pipeline = pipeline("sentiment-analysis")

transformer_labels = []

for review in data['reviewText_clean'].values:
    sentiment_list = transformer_pipeline(review)
    sentiment_label = [sent['label'] for sent in sentiment_list]
    transformer_labels.append(sentiment_label)

data['transformer_sentiment_label'] = transformer_labels

print(data['transformer_sentiment_label'].value_counts().plot.bar())