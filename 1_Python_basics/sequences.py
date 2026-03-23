#Using Methods - Exercise #1
#Append the number 100 to the Numbers list.

Numbers = [15, 40, 50]
Numbers.append(100)

#Using Methods - Exercise #2
#With the help of the .extend() method, add the numbers 115 an 140 to the Numbers list.

Numbers = [15, 40, 50, 100]
Numbers.extend([115, 140])

#Using Methods - Exercise #3
#Print a statement, saying "The fourth element of the Numbers list is" followed by the value of the fourth element of the Numbers list. Ensure you use a trailing comma to concatenate the statement with the value.

#Wrong
Numbers = [15, 40, 50, 100, 115, 140]
#"print("The fourth element of the Numbers list is 'Numbers.len(3)'")

#Correct way
Numbers = [15, 40, 50, 100, 115, 140]
print('The fourth element of the Numbers list is', Numbers[3])

#Using Methods - Exercise #4
#Currently, how many elements are there in the Numbers list?

#Wrong
Numbers = [15, 40, 50, 100, 115, 140]
print(Numbers.len())

#Correct way
Numbers = [15, 40, 50, 100, 115, 140]
len(Numbers)

#Question 1:
#Which is the syntax for invoking a method in Python?

#Correct answer:
#Name of the object, dot operator, name of the method, parenthesses