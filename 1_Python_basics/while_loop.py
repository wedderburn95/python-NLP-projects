

#Wrong code 
#x = 30
#while  x <= 30:
#    print(x,  end = " ")
#    x = x + 2 and x != 2 * %

#Short answer: No, that code is not correct, but you’re very close conceptually 👍
#Let’s break down why and then show the correct solution.
#What the question asks
#Print all odd numbers from 0 to 30 on the same row using a while loop.
#Odd numbers between 0 and 30 are:
#1 3 5 7 9 11 13 15 17 19 21 23 25 27 29
#What’s wrong with your code
#x = 30
#while x <= 30:
#    print(x, end=" ")
#    x = x + 2 and x != 2 * %

#Issues:
#Starting value
#You start at x = 30, which is even.
#To print odd numbers, you should start at 1.
#Loop condition
#while x <= 30: is fine, but since you start at 30, the loop only runs once.
#Invalid syntax
#x = x + 2 and x != 2 * %
#and is a logical operator, not used for math updates.
#% is incomplete and causes a syntax error.
#You don’t need any condition here—just increment.

#Correct code
x = 1
while x < 30:
    print(x, end = " ")
    x = x + 2

#Why this works:

#Starts at the first odd number

#Increments by 2, staying odd

#Stops at 30

#Prints on one row using end=" "