# Go to "Multiprocessing Error Explanation" in chat GPT
import pandas as pd #Data manipulation and analysis, Working with structured data (tables, CSV files, Excel files), Creating Dataframes

import re #This is to clean up the text, Pattern matching, search and replace text

from nltk.corpus import stopwords #Used to remove common words i.e. "the, is, and, of"
from  nltk.tokenize import word_tokenize #Used for splitting text into words (tokenization).
from nltk.stem import PorterStemmer #Used for stemming (reducing words to their root form).

from gensim.models import LsiModel #LSA Model= Used for Latent Semantic Indexing (LSI).
import gensim  #gensim tries to use multiprocessing. MS Windows doesn't like this. 
import gensim.corpora as corpora #Creating dictionaries from text, Converting text to numerical format (Bag-of-Words).
from gensim.models.coherencemodel import CoherenceModel #Measure how good your topic model is. Evaluate topic interpretability

import matplotlib.pyplot as plt #Data visualization. Creating charts and graphs

def main():
    data = pd.read_csv("news_articles.csv")
    #print(data.head)
    data.info()

    #Clean Data
    # take just the content of the article, lowercase and remove punctuation
    articles = data['content'].str.lower().apply(lambda x: re.sub(r"([^\w\s])", "", x))

    # stop word removal
    en_stopwords = stopwords.words('english')
    articles = articles.apply(lambda x: ' '.join([word for word in x.split() if word not in (en_stopwords)]))

    # tokenize
    articles = articles.apply(lambda x: word_tokenize(x))

    # stemming (done for speed as we have a lot of text)
    ps = PorterStemmer()
    articles = articles.apply(lambda tokens: [ps.stem(token) for token in tokens])

    #print(articles)

    #Vectorization

# create dictionary of all words
    dictionary = corpora.Dictionary(articles)
    #print(dictionary)

    # vecotize using bag of words into a document term matrix
    doc_term = [dictionary.doc2bow(text) for text in articles] #doc_term is our document term matrix
    #print(doc_term)

    #LDA
    # specify number of topics
    num_topics = 2

    # create LDA model
    lda_model = gensim.models.LdaModel(corpus=doc_term, id2word=dictionary, num_topics=num_topics)
    #print(lda_model.print_topics(num_topics=num_topics, num_words=5))

    #Determine Number of Topics
    # generate coherence scores to determine an optimum number of topics
    lsamodel = LsiModel(doc_term, num_topics=num_topics, id2word= dictionary)
    #print(lsamodel.print_topics(num_topics=num_topics, num_words= 5))

    #Determine Number of Topics
    # generate coherence scores to determine an optimum number of topics
    coherence_values = []
    model_list = []

    min_topics = 2
    max_topics = 11

    for num_topics_i in range(min_topics, max_topics+1):
        model = LsiModel(doc_term, num_topics=num_topics_i, id2word = dictionary, random_seed=0)
        model_list.append(model)
        coherence_model = CoherenceModel(model=model, texts=articles, dictionary=dictionary, coherence='c_v')  #coherence='c_v' means how often the top words of a topic actually appear together in the documents
        coherence_values.append(coherence_model.get_coherence()) # calculate the coherence score. This code triggers multiprocessing in Windows

    plt.plot(range(min_topics, max_topics+1), coherence_values)
    plt.xlabel("Number of Topics")
    plt.ylabel("Cohence score")
    plt.legend(("coherence_values"), loc='best')
    plt.show()

    final_n_topics = 3
    lsamodel_f = LsiModel(doc_term, num_topics=final_n_topics, id2word=dictionary)
    print(lsamodel_f.print_topics(num_topics=final_n_topics, num_words=5))
if __name__ == "__main__":
    main()