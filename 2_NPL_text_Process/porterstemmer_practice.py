from nltk.stem import PorterStemmer
ps = PorterStemmer()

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