import re


customer_reviews =['sam was a great help to me in the store', 
 'the cashier was very rude to me, I think her name was eleanor', 
 'amazing work from sadeen!', 
 'sarah was able to help me find the items i needed quickly', 
 'lucy is such a great addition to the team', 
 'great service from sara she found me what i wanted']

sarahs_reviews = []
pattern_to_find = r"sarah?"

for string in customer_reviews:
    if (re.search(pattern_to_find, string)):
        sarahs_reviews.append(string)

#print(sarahs_reviews)

sam_reviews = []
pattern_to_find_sam = r"sam?"

for string in customer_reviews:
    if (re.search(pattern_to_find_sam, string)):
        sam_reviews.append(string)

#print(sam_reviews)

eleanor_reviews = []
pattern_to_find_eleanor = r'eleanor'

for string in customer_reviews:
    if ( re.search(pattern_to_find_eleanor, string)):
        eleanor_reviews.append(string)

#print(eleanor_reviews)

name_reviews = []
pattern_to_find_name = r'name?'

for string in customer_reviews:
    if (re.search(pattern_to_find_name, string)):
        name_reviews.append(string)

print(name_reviews)

a_reviews = []
pattern_to_find_a = r"^a"

for string in customer_reviews:
    if (re.search(pattern_to_find_a, string)):
        a_reviews.append(string)

print(a_reviews)

y_reviews = []
pattern_to_find_y = r"y$"

for string in customer_reviews:
    if (re.search(pattern_to_find_y, string)):
        y_reviews.append(string)

print(y_reviews)


needwant_reviews = []
pattern_to_find_nw = r"(need|want)ed"

for string in customer_reviews:
    if (re.search(pattern_to_find_nw, string)):
        needwant_reviews.append(string)

print(needwant_reviews)

# How to remove punctuations
no_punct_reviews = []
pattern_to_find_np = r"[^\w\s]" #^= "not", \w = word character, \s = whitespaces
                                # What this means is "Find anything that is not a word character and not a space"
for string in customer_reviews:
    no_punct_string = re.sub(pattern_to_find_np, "", string)
    no_punct_reviews.append(no_punct_string)

print(no_punct_reviews)