#import nltk
#nltk.download("punkt_tab")

from nltk.tokenize import word_tokenize, sent_tokenize

sentence = "Her cat's name is Luna. Her dog's name is max"
print(sent_tokenize(sentence))

sentence = "Her cat's name is Luna."
print(word_tokenize(sentence))

sentence_2 = "Her cat's name is Luna."
print(word_tokenize(sentence_2.lower()))

sentence_2 = "Her cat's name is Luna."
print(word_tokenize(sentence_2))


#print("NLTK imported successfully")