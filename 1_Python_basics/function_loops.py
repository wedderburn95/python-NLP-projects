def count(numbers):
    total = 0
    for x in numbers:
        if x < 20:
            total += 1
    return total

list_1 = [1, 3, 7, 15, 23, 43, 65, 98, 17]

print(count(list_1))


#Conditional Statements, Functions, and Loops - Exercise #1
#You are provided with the nums list. Define a function called count() containing a while loop to count the number of values in the nums list that are lower than 20.
nums = [1,35,12,24,31,51,70,100]

def count(i):
    t = 0
    for x  in i:
        if x < 20:
            t += 1
    return t    
