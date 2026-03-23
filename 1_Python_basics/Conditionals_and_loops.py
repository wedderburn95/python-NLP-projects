for n in range(10):
    print(2 ** n, end=" ")

for x in range(20):
    if x % 2  == 0:
        print (x, end = " ")
    else:
        print ("Odd", end = " ")

x = [0, 1, 2]
for item in x:
    print (item, end=" ")

for item in range(len(x)):
    print (x[item], end = " ")


#This  would be wrong:
#for item in range(x): = 'list' object cannot be interpreted as an integer
#for item in range('x'): = 'str' object cannot be interpreted as an integer

#Conditional Statements and Loops - Exercise #1
#Create a For loop that will print all the variables from a given list multiplied by 2. Let the list contain all numbers from 1 to 10. Create it with the help of the range() function.
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for x in range(0, 11):
    if x <= 10:
        print(x * 2)

#Conditional Statements and Loops - Exercise #2
#Create a small program that runs a loop over all values from 1 to 30. Let it print all odd numbers on the same line, and in the place of the even numbers, it should print "Even". Use the range() function to help solve this exercise.

for x in range(1,31):
    if x % 2 == 1:
        print (x, end = " ")
    else:
        print ("Even", end = " ")

#Wrong code
#x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19,  20, 21, 22,  23, 24, 25, 26, 27, 28, 29, 30]
#for x in range(31):
#    x <= 30
#    if x % 2 == 0:
#        print("Even", end=" ")
#    else:
#        print("Odd", end=" ")

#Conditional Statements and Loops - Exercise #2
#reate a small program that runs a loop over all values from 1 to 30. Let it print all odd numbers on the same line, and in the place of the even numbers, it should print "Even". Use the range() function to help solve this exercise.

for x in range(1, 31):
    if x % 2 == 0:
        print("Even", end=" ")
    else:
        print(x, end="  ")