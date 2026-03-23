def plus_ten(a):
    return a + 10
print(plus_ten(2))

#Creating a Function with a Parameter - Exercise #1
#Define a function called multiplication_by_2(x) that returns a value equal to its argument multiplied by 2.

def multiplication_by_2(x):
    return x * 2
print(multiplication_by_2(10))

#Creating a Function with a Parameter - Exercise #2
#Define a function called division_by_2(x) that returns a float value equal to its argument divided by 2.

def division_by_2(x):
    return x / 2
print(division_by_2(10))


#Another Way to Define a Function - Exercise #1
#Define a function called exponentiation_exp_2(x) that states the value of the argument accompanied by the phrase "Raised to the power of 2:" and returns a value equal to its argument raised to the power of 2. This time, use a new variable, called result, in the body of the Function. Call the function with some argument to verify it works properly.

def exponentiation_exp_2(x):
    print("Raised to the power of 2:", x)
    result = x ** 2
    return result

print(exponentiation_exp_2(5))