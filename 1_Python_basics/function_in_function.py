def wage(rnr):
    return rnr * 25

def w_bonus(Dodo):
    return wage(Dodo) + 50

print(wage(8), w_bonus(8))

#Using a Function in Another Function - Exercise #1
#Define a function called plus_five() that adds 5 to its argument. Then, define another function named m_by_3() that multiplies the argument (the result obtained from plus_five()) by 3. Verify your code was correct by calling the second function with an argument of 5. Was your output equal to 30?

def plus_five(dog):
    return dog + 5
    
def m_by_3(cat):
    return plus_five(cat) * 3
    
print(m_by_3(5))