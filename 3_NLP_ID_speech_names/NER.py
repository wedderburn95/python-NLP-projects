import spacy
from spacy import displacy
from spacy import tokenizer
from IPython.display import HTML, display
import re

nlp = spacy.load('en_core_web_sm')

google_text = "Google was founded on September 4, 1998, by computer scientists Larry Page and Sergey Brin while they were PhD students at Stanford University in California. Together they own about 14% of its publicly listed shares and control 56% of its stockholder voting power through super-voting stock. The company went public via an initial public offering (IPO) in 2004. In 2015, Google was reorganized as a wholly owned subsidiary of Alphabet Inc. Google is Alphabet's largest subsidiary and is a holding company for Alphabet's internet properties and interests. Sundar Pichai was appointed CEO of Google on October 24, 2015, replacing Larry Page, who became the CEO of Alphabet. On December 3, 2019, Pichai also became the CEO of Alphabet."
#print(google_text)
spacy_doc = nlp(google_text)
for word in spacy_doc.ents:
    print(word.text, word.label_) #.label: a numeric ID of the entity, .label_:a human-readable label

html = displacy.render(spacy_doc, style="ent", jupyter=False)
#print(display(HTML(html))) #This will only display in Jupyter. displacy.render() + display(HTML(...)) only works in Jupyter-style environments, not in a normal VS Code Python script.
google_text_clean = re.sub(r'[^\w\s]', '', google_text).lower()
#print(google_text_clean)


spacy_doc = nlp(google_text)
for word in spacy_doc.ents:
    print(word.text, word.label_) #.label_:a human-readable label
#Result:
#Google ORG
#September 4, 1998 DATE
#Larry Page PERSON
#Sergey Brin PERSON
#PhD WORK_OF_ART
#Stanford University ORG
#California GPE
#about 14% PERCENT
#56% PERCENT
#IPO ORG
#2004 DATE
#2015 DATE
#Google ORG
#Alphabet Inc. ORG
#Alphabet ORG
#Alphabet ORG
#Sundar Pichai PERSON
#Google ORG
#October 24, 2015 DATE
#Larry Page PERSON
#Alphabet GPE
#December 3, 2019 DATE
#Pichai PERSON
#Alphabet GPE

spacy_doc = nlp(google_text)
for word in spacy_doc.ents:
    print(word.text, word.label) #.label: a numeric ID of the entity
#Result:
#Google 383
#September 4, 1998 391
#Larry Page 380
#Sergey Brin 380
#PhD 388
#Stanford University 383
#California 384
#about 14% 393
#56% 393
#IPO 383
#2004 391
#2015 391
#Google 383
#Alphabet Inc. 383
#Alphabet 383
#Alphabet 383
#Sundar Pichai 380
#Google 383
#October 24, 2015 391
#Larry Page 380
#Alphabet 384
#December 3, 2019 391
#Pichai 380
#Alphabet 384