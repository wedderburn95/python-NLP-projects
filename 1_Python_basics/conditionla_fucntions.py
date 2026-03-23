def add_10(m):
    if m >= 100:
        m = m + 10
        return m
    else:
        return "Save more money!"
    
print(add_10(110))
print(add_10(10))

#Combining Conditional Statements and Functions - Exercise #1
#Define a function, called compare_the_two(), with two arguments. If the first one is greater than the second one, let it print "Greater". If the second one is greater, it should print "Less". Let it print "Equal" if the two values are the same number.

def compare_the_two(x, y):
    if x > y:
        print("Greater")
    elif x < y:
        print("Less")
    else:
        print("Equal")

print(compare_the_two(100, 50))

def compare_the_two(x, y):
    if x > y:
        return "Greater"
    elif x < y:
        return "Less"
    else:
        return "Equal"