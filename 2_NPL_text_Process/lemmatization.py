#lemmatization focuses on finding the valid base forms of words based on their meanings and grammatical rules, while stemming simplifies words into crude roots that may not always be valid.
#This distinction highlights how lemmatization provides more accurate linguistic interpretations compared to stemming.

from nltk.stem import PorterStemmer, WordNetLemmatizer

ps = PorterStemmer()
lemmatizer = WordNetLemmatizer()

connect_tokens = ['connecting', 'connected', 'connectivity', 'connect', 'connects']

for string in connect_tokens:
    print(string, ": ", ps.stem(string))

print('\n')
learn_tokens = ['learned', 'learning', 'learn', 'learns', 'learner', 'learners']

for l in learn_tokens:
    print(l, ": ", ps.stem(l))

print('\n')

likes_tokens = ['likes', 'better', 'worse']

for t in likes_tokens:
    print(t, ": ", ps.stem(t))

#Lemmatization
print('\n===Lemmatization===\n')

for i in connect_tokens:
    print(i, ": ", lemmatizer.lemmatize(i, pos="v"))
print('\n')
for i in likes_tokens:
    print(i, ": ", lemmatizer.lemmatize(i, pos="v"))