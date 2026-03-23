

#Notable Built-in Functions in Python - Exercise #9
#Create a function, called distance_from_zero(), that returns the absolute value of a provided single argument and prints a statement "Not possible" if the argument provided is not a number. To solve the task, use the type() function in the body of distance_from_zero().

#Call the function with the values of -10 and "cat" to verify it works correctly.

def distance_from_zero(x):
    if type(x) == int or type(x) == float:
        return abs(x)
    else:
        print("Not possible")
    
distance_from_zero(-10)
distance_from_zero("cat")



#For this instruction "Create a function, called distance_from_zero(), that returns the absolute value of a provided single argument and prints a statement "Not possible" if the argument provided is not a number. To solve the task, use the type() function in the body of distance_from_zero().

#Call the function with the values of -10 and "cat" to verify it works correctly." is this the correct answer "def distance_from_zero(x,y):
#    return abs(x)
#    if not number(value, (int, float)):
#        print("Not possible")
    
#distance_from_zero(-10, "cat")"?

#Correct Version (Using type() as required)
#def distance_from_zero(x):
#    if type(x) == int or type(x) == float:
#      return abs(x)
#    else:
#        print("Not possible")

# Test calls
#print(distance_from_zero(-10))  # Should return 10
#distance_from_zero("cat")       # Should print "Not possible"

#🔍 Explanation (Simple)
#✔️ type(x) == int or type(x) == float

#We check if the input is a number.
#If yes → return its absolute value.
#If not → print "Not possible".

#✔️ abs(x)

#Turns:

#abs(-10) → 10

#abs(3.5) → 3.5

#❌ abs("cat") would crash

#So we check the type first.

#1.
def square_if_number(x):
    if type(x) == int or type(x) == float:
        return x ** 2
    else:
        print("Not a number")

#2. get_length_if_string()
#Goal:
#Write a function get_length_if_string() that returns the length of the argument ONLY if it is a string.
#If not a string, print "Invalid type".

#Built-in function: len(), type()
#Test with:

#get_length_if_string("Python")

#get_length_if_string(2024)

#Wrong
def get_length_if_string(x):
    if type() == len(): #type() needs an argument. Do not compare type to len()
#len() is a function, not a type.
        return str() #You want to return the length of the string, not convert anything.
    else:
        print("Invalid type")

#Correct code
def get_length_if_string(x):
    if type(x) == str:
        return len(x)
    else:
        print("Invalid type")

#3. safe_divide()

#Goal:
#Create a function safe_divide(a, b) that returns a / b, but:
#If either argument is NOT a number → print "Inputs must be numbers"
#If dividing by zero → print "Cannot divide by zero"
#Built-in: type(), maybe abs() for fun

#Test with:
#safe_divide(10, 2)
#safe_divide(10, 0)
#safe_divide("cat", 3)

def safe_divide(a, b):
    # Check if both a and b are numbers
    if (type(a) == int or type(a) == float) and (type(b) == int or type(b) == float):        
        if b == 0: # Check for zero division
            print("Cannot  divide by zero")
        else:
            return a / b
    else:
        print("Inputs must be numbers")


#first_letter()
#Goal:
#Create a function first_letter(word) that returns the first character of the string.
#If argument is NOT a string, print "Not a string".

#Built-in: len(), type()

#Test with:
#first_letter("Python")
#first_letter(12345)

#Wrong
def first_letter(x):
    if type(x) == len(): #type(x) == len() is incorrect → len() needs an argument.
        return x #You're returning the whole string, not the first letter.
    else:
        "Not  a string" #The error message needs to be printed.
        #You want to check if x is a string, not compare it to len().

#Correct
def first_letter(x):
    if  type(x) == str: #Check if x is a string
        return x[0] #Return the first letter
    else:
        print("Not a string") #If not a string


#5.
#convert_to_int()

#Goal:
#Make a function convert_to_int(x) that tries to convert the input into an integer using int().

#If conversion fails, print "Conversion error".

#Built-in: int(), type()

#Test with:
#convert_to_int("42")
#convert_to_int("hello")
#convert_to_int(3.99)

#Wrong
def convert_to_int(x):
    if type(x) == int:
        return x
    else:
        print("Conversion error")

#Correct answer
def convert_to_int(x):
    if type(x) == int: #Checks if x already an integer?
        return x #If yes → just return it.
    elif type(x) == float or type(x) == str: #Checks if x is a float (like 3.14) OR a string (like "42")?
        return int(x) #If YES → convert it
    else:
        print("Conversion error") #This runs when none of the above are true.
#Meaning:
#❌ x is NOT an int
#❌ x is NOT a float
#❌ x is NOT a string

#Visual Diagram
#        ┌──────────────────────────────┐
#        │          x comes in          │
#        └──────────────────────────────┘
#                      │
#                      ▼
#        ┌──────────────────────────────┐
#        │ Is x an int?                 │
#        └──────────────────────────────┘
#              │ Yes                         │ No
#              ▼                              ▼
#     Return x unchanged       ┌────────────────────────────────┐
#                             │ Is x a float OR a string?      │
#                              └────────────────────────────────┘
#                                   │ Yes              │ No
#                                   ▼                  ▼
#                     Return int(x)         Print "Conversion error"

#6 — is_even_number(x)
#Goal:

#Write a function is_even_number(x) that:
# -Prints "Even" if x is an even integer
# -Prints "Odd" if x is an odd integer
# -Prints "Not an integer" if x is NOT an integer

#Built-in function:
#type()

#Example behavior:
##is_even_number(10)  → Even
#is_even_number(7)   → Odd
#is_even_number("cat") → Not an integer

#Wrong
#def is_even_number(x):
#            even = % == 2 = 0  ("even = % == 2 = 0" is not valid Python syntax.)
#                               (% must come after a number: x % 2)
#           if type(x) == even: (type(x) should be compared to int, not to your “even” variable)
#                return x
#           else:
#                  return "Not  an integer"

#Correct answer
def  is_even_number(x):
    if type(x) == int:
        if x % 2 == 0:
            print("Even")
        else:
            print("Odd")
    else:
        print("Not an integer")

is_even_number(10)
is_even_number(7)
is_even_number("Cat")

#7
#Practice Problem #7 — get_last_item(x)
#Goal:
#Write a function get_last_item(x) that:
     #Returns the last item if x is a list
     #Prints "Not a list" if x is NOT a list

#Rules:
#Use type()
#Use indexing (like x[-1])

#✔ Example behavior:

#get_last_item([10, 20, 30]) → 30
#get_last_item(["a", "b", "c"]) → "c"
#get_last_item("hello") → Not a list
#get_last_item(123) → Not a list

#Wrong
#def get_last_item(x):
#      if type(x) == [] -#type(x) == [] is incorrect — [] is a list literal, not a type
#                       -#You must compare with list, like this: type(x) == list
##                      -#Missing colon : after the if statement
#          return x[-1] 
#     else:
#          print("Not a list")

#Correct Answer
def get_last_item(x):
    if type(x) == list:     #Check if x is a list
        return x[-1]        #If yes → return last item
    else:
        print("Not a list") #If not a list

print(get_last_item([10, 20, 30]))   # 30
get_last_item("hello")               # Not a list


#Practice Problem 
#8 — get_absolute_sum(a, b)
#Goal:
#Write a function get_absolute_sum(a, b) that:
#Returns the sum of the absolute values of a and b
#If either input is NOT a number, print: "Invalid input"

#Rules:
#Use abs()
#Use type()
#Accept integers and floats only

#Wrong code
def get_absolute_sum(a, b):
    if type(a) == int or type(b) == int: # You only check if one of the values is an int
                                         # → You need to check both inputs
                                         # You forgot to allow floats
        print(a + b)                     # You must use abs()
                                         # You should return the sum, not print it
    else:
        return "Invalid input"           # If input is invalid → print("Invalid input")
    
#Correct Code
def get_absolute_sum(a, b):
    if (type(a) == int or type(a) == float) and (type(b) == int or type(b) == float):
        return abs(a) + abs(b)
    else:
        print("Invalid input")

print(get_absolute_sum(-3, 7))      # 10
print(get_absolute_sum(-5, -12))    # 17
print(get_absolute_sum(4.5, -2))    # 6.5
get_absolute_sum("dog", 8)          # Invalid input



#Practice Problem #9 — max_of_list(x)
#Goal:

#Write a function max_of_list(x) that:
#Returns the largest number in the list x
#If x is not a list, print: "Not a list"
#If the list is empty, print: "Empty list"

#Rules:
#Use type()
#Use the built-in function max()
#Handle three cases:
#✔ valid list
#❌ not a list
#❌ empty

#Wrong code
def max_of_list(x):
    if type(x) == list:
        return max(x)       # If the list is empty, max([]) will cause an error
    elif type(x) != list:   # elif type(x) != list is redundant — it covers everything already
        return "Not a list"
    else:                   # The else will never be reached (because of "return")
        print("Not a list") # The problem asked to print "Empty list" for empty lists

#Correct code
def max_of_list(x):
    if type(x) != list:
        print("Not a list") # Make sure it's a list
    elif len(x) == 0:
        print("Empty list") # Handle empty list
    else:
        return max(x)       # Otherwise return the max

print(max_of_list([1, 5, 3]))  # 5
print(max_of_list([-10, -2]))  # -2
max_of_list([])                # Empty list
max_of_list("hello")           # Not a list


#Problem #10: safe_divide(a, b)
#Your task:

#Write a function safe_divide(a, b) that:
#Takes two arguments, a and b.
#Checks whether both are numbers (int or float).
#If they are numbers, return the result of a / b.
#If b is zero, return "Cannot divide by zero".
#If either argument is not a number, return "Invalid input".

#Wrong
def safe_divide(a, b):
    if type(a) == int or  type(a) == float and type(b) == int or type(b) == float:
        return a / b
    elif type(b) != int:
        return "Cannot divide by zero"
    else:
        return "Invalid input"
    
#Correct code
def safe_divide(a, b):
    # First: check if both are numbers
    if (type(a) == int or type(a) == float) and (type(b) == int or type(b) == float):
        # Then: check for zero division
        if b == 0:
            return "Cannot divide by zero"
        else:
            return a / b
    else:
        return "Invalid input"
    

#11 (Your Turn!)
#Problem #11: safe_index
#❗ Write a function safe_index(lst, index) that:

#Returns the item at position index
#BUT only if:
# -lst is a list
# -index is an integer
# -the index is within range

#Otherwise return:
# -"Invalid input" if types are wrong
# -"Index out of range" if the index is too big or too small

#wrong
def safe_index(x):
    if type(x) == list: #Good start — your idea was correct:
        return x[-1] # "x[] is invalid Python"
    
# Correct code
def safe_index(lst, index):
    # Step 1: check types
    if type(lst) == list and type(index) == int:
        # Step 2: check range
        if index >= 0 and index < len(lst):
            # Step 3: return item
            return lst[index]
        else:
            return "Index out of range"
    else:
        return "Invalid input"