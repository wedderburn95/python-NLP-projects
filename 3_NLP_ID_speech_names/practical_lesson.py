import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import spacy
import re
import pandas as pd
import matplotlib.pyplot as plt

#Load Data
bbc_data = pd.read_csv("bbc_news.csv")
#print(bbc_data.head())
#print(bbc_data.info())

titles = pd.DataFrame(bbc_data['title'])
#print(titles.head())

    #Clean data
#lowercase
titles['lowercase']  = titles['title'].str.lower()
#print(titles.head())

# stop word removal
en_stopwords = stopwords.words('english')
titles['no_stopwords'] = titles['lowercase'].apply(lambda x: ' '.join(word for word in x.split() if word not in (en_stopwords)))
#print(titles.head())

# puntuation removal
titles['no_stopwords_no_punct'] = titles.apply(lambda x: re.sub(r'([^\s\w])', "", x['no_stopwords']), axis=1)
#print(titles.head)

#tokenize
titles['tokens_raw'] = titles.apply(lambda x: word_tokenize(x['title']), axis=1)
titles['tokens_clean'] = titles.apply(lambda x: word_tokenize(x['no_stopwords_no_punct']), axis=1)
#print(titles.head())

#lemmatizing
lemmatizer = WordNetLemmatizer()
titles["tokens_clean_lemmatized"] = titles["tokens_clean"].apply(lambda tokens: [lemmatizer.lemmatize(token) for token in tokens ])
#print(titles.head())

# create lists for just our tokens
tokens_raw_list = sum(titles['tokens_raw'], []) #unpack our lists into a single list
tokens_clean_list = sum(titles['tokens_clean_lemmatized'], [])

#POS tagging (Part of Speech tagging)

nlp = spacy.load('en_core_web_sm')

# create a spacy doc from our raw text - better for pos tagging
spacy_doc = nlp(' '.join(tokens_raw_list))

# extract the tokens and pos tags into a dataframe
pos_df = pd.DataFrame(columns=['tokens', 'pos_tag'])

for token in spacy_doc:
     pos_df = pd.concat([pos_df, pd.DataFrame.from_records([{'token': token.text, 'pos_tag': token.pos_}])], ignore_index=True)

# token frequency count
pos_df_counts = pos_df.groupby(['token', 'pos_tag']).size().reset_index(name='counts').sort_values(by='counts', ascending=False)
#print(pos_df_counts.head(10))

# most common nouns
nouns = pos_df_counts[pos_df_counts.pos_tag == "NOUN"][0:10]
#print(nouns)

# most common verbs
verbs = pos_df_counts[pos_df_counts.pos_tag == "VERB"][0:10]
#print(verbs)

# most common adjectives
adj = pos_df_counts[pos_df_counts.pos_tag == "ADJ"][0:10]
#print(adj)

#NER (Name Entity Recognition)
# extract the tokens and entity tags into a dataframe
ner_df = pd.DataFrame(columns=['token', 'ner_tag'])

for token in spacy_doc.ents:
     if pd.isna(token.label_) is False:
          ner_df = pd.concat([ner_df, pd.DataFrame.from_records(
               [{'token': token.text, 'ner_tag': token.label_}])], ignore_index=True)
#print(ner_df.head())

# token frequency count
ner_df_counts = ner_df.groupby(['token', 'ner_tag']).size().reset_index(name='counts').sort_values(by='counts', ascending=False)
print(ner_df_counts.head(10))

# most common people
people = ner_df_counts[ner_df_counts.ner_tag == "PERSON"][0:10]
#print(people)

# most common places
places = ner_df_counts[ner_df_counts.ner_tag == "GPE"][0:10]
#print(places)
