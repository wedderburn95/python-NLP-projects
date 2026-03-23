def raise_to_the_power_of_2(x):
    return 2 ** x

print(raise_to_the_power_of_2(3))

raise_to_the_power_of_2_lambda = lambda x: x ** 2

print(raise_to_the_power_of_2_lambda(3))

print((lambda x: x/2) (11))

sum_xy = lambda x, y: x + y
print(sum_xy(2, 3))

sum_xy = lambda x, y: x + y(x)
#print(sum_xy(2, 3))  line 15, in <lambda> sum_xy = lambda x, y: x + y(x)
#                                                                    ~^^^
#TypeError: 'int' object is not callable

#    print(sum_xy(5))     print(sum_xy(5))
#          ~~~~~~^^^
#TypeError: <lambda>() missing 1 required positional argument: 'y'

print(sum_xy(2, lambda x:  x+ 3))

#Python Anonymous Functions - Exercise #3
#Define a Lambda function named product_xy that returns the product of two parameters, x and y. Execute it with arguments 4 and 20, respectively.

product_xy = lambda x, y: x * y
print(product_xy(4, 20))

#Python Anonymous Functions - Exercise #4
#Create a lambda function that returns the output of the following mathematical expression. Execute it with an argument of 3.
#(135 - x ** 3) ** 4 / (1 + x) ** 5)

#Wrong answer:
#math_expression = lambda x: (3 * x**3) + (2 * x**2) + x + 5

#Correct answer:
print((lambda x: (135 - x ** 3) ** 4 / (1 + 3) ** 5)(3))

