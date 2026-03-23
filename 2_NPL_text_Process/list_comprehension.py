numbers = [1, 13, 4, 5, 63, 100]
print(numbers)

new_numbers = []

for n in numbers:
    new_numbers.append(n * 2)

print(new_numbers)

new_numbers = [n * 2 for n in numbers]
print(new_numbers)

for i in range(2):
    for j in range(5):
        print(i + j,  end="")

new_list_comprehension_1 = [i + j for i in range(2) for j in range(5)]
print(type(new_list_comprehension_1))
print(new_list_comprehension_1)

new_list_comprehension_2  = [[i + j for i in range(2)] for j in range(5)]
print(type(new_list_comprehension_2))
print(new_list_comprehension_2)

print(type(new_list_comprehension_1[1]))
print(type(new_list_comprehension_2[1]))

list(range(1,11))

[num ** 3 for num in range(1,11) if num % 2 != 0]

[num ** 3 if num % 2 != 0 else "even" for num in range(1, 11)]



#Python List Comprehensions - Exercise #2
#The following code cell will execute a nested loop that will deliver all possible combinations of the elements from the products_on_sale, sale_prices and quantities lists:

#for chair_type in products_on_sale:
#    for price in sale_prices:
#        for quantity in quantities:
#            print ([chair_type, price*quantity])
#Use a list comprehension to obtain the same output. Store it in a variable called sales_revenue.

#If your solution is correct, the contents of the sales_revenue variable will appear in the User Logs.

#Wrong code:
products_on_sale = ['Chair_Type_1', 'Chair_Type_2', 'Chair_Type_3', 'Chair_Type_4']
sale_prices = [100, 120, 135, 150]
quantities = [1000, 1500, 1300]

#sales_revenue = []

#for Chair_Type_1 in products_on_sale:
#    for price in sale_prices:
#        for quantity in quantities:
#            print([Chair_Type_1, price * quantity])

#sales_revenue = [[Chair_Type_1, price * quantity] for Chair_Type_1 in products_on_sale for price in #sale_prices for quantity in quantities]
#print(sales_revenue)

#Correct code:

products_on_sale = ['Chair_Type_1', 'Chair_Type_2', 'Chair_Type_3', 'Chair_Type_4']
sale_prices = [100, 120, 135, 150]
quantities = [1000, 1500, 1300]
 
#sales_revenue = [[chair, price * qty]
#                 for chair in products_on_sale
#                 for price in sale_prices
#                 for qty in quantities]

#Python List Comprehensions - Exercise #3
#Use a list comprehension to return a list with all even numbers between 1 and 10 inclusive, multiplied by 10.

#Please remember to use the print() function to print out the desired output.

print([num * 10 for num in range(1, 11) if num % 2 == 0])


#Python List Comprehensions - Exercise #4
#We consider the previous answer as the Pythonic way to obtain the output because it involved the use of a list comprehension.

#Can you devise a method to achieve the same output—returning a list with all even numbers between 1 and 10, inclusive, each multiplied by 10—using a "non-Pythonic" approach, specifically without employing list comprehensions?

#To solve the exercise, start with an empty list named new_list and append the required values to it.
#Wrong answer:
#new_list = []
#for num in range(1, 11):
#    for num * 10:
#        new_list.append(num):
#            if num % 2 == 0
#print(new_list)

#Correct answer:
new_list = []
 
for num in range(1, 11):
    if num % 2 == 0:
        new_list.append(num * 10)
        
print(new_list)


#Python List Comprehensions - Exercise #5
#Using list comprehension, return a list that contains the element from range(1, 11) multiplied by 10 if the number is even, and "None" if that number is odd.

#Please use num as an iteration variable name in the required list comprehension.

#Wrong code:
#print([num * 10 for num in range(1, 11) if num % 2 == 0 else "None" num % 2 != 0])

#Corret code:
print([num * 10 if num % 2 == 0 else 'None' for num in list(range(1, 11))])

