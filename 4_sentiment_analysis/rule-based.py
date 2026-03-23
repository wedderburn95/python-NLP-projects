from textblob import TextBlob
import torch
print(torch.__version__)

def main():
    sentence_2 = "i had a great time at the movie but the parking was terrible"
    sentence_3 = "i had a great time at the movie but the parking wasn't great"
    sentence_1 = "i had a great time at the movie it was really funny"
    sentence_4 = "i went to see a movie"

    #print(sentence_1)
    sentiment_score_1 = TextBlob(sentence_1)
    #print(sentiment_score_1.sentiment.polarity)

    #print(sentence_2)
    sentiment_score_2 = TextBlob(sentence_2)
    #print(sentiment_score_2.sentiment.polarity)

    #print(sentence_3)
    sentiment_score_3 = TextBlob(sentence_3)
    #print(sentiment_score_3.sentiment.polarity)

    #print(sentence_4)
    sentiment_score_4 = TextBlob(sentence_4)
    #print(sentiment_score_4.sentiment.polarity)

    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    vader_sentiment = SentimentIntensityAnalyzer()

    #print(sentence_1)
    #print(vader_sentiment.polarity_scores(sentence_1))
    #Result: {'neg': 0.0, 'neu': 0.578, 'pos': 0.422, 'compound': 0.807} ('compund' is the "overall sentiment value")

    #print(sentence_2)
    #print(vader_sentiment.polarity_scores(sentence_2))

    #print(sentence_3)
    #print(vader_sentiment.polarity_scores(sentence_3))

    #print(sentence_4)
    #print(vader_sentiment.polarity_scores(sentence_4))

    import transformers
    from transformers import pipeline

    sentiment_pipeline =  pipeline("sentiment-analysis")

    print(sentence_1)
    print(sentiment_pipeline(sentence_1))

    #print(sentence_2)
    #print(sentiment_pipeline(sentence_2))

    #print(sentence_3)
    #print(sentiment_pipeline(sentence_3))

    #print(sentence_4)
    #print(sentiment_pipeline(sentence_4))

    specific_model = pipeline("sentiment-analysis", model="finiteautomata/bertweet-base-sentiment-analysis")

    print(sentence_1)
    print(specific_model(sentence_1))

if __name__ == '__main__':
    main()
