


#Tuples - Exercise #4
#Create a function called rectangle_info() that takes the length and width of a rectangle as arguments. The function should then return the area and the perimeter of the rectangle. Call the function with arguments 2 and 10 to verify it worked correctly.

#Wrong
#def rectangle_info(length, width):
#    A = length ** x
#    P = 4  * width
#    print("Area of a rectangle")
#    return length,width

#Correct code
def rectangle_info(x,y):
    A = x * y
    P = 2 * (x + y)
    print("Area of a Parameter:")
    return A, P

print(rectangle_info(2,10))
#OR
def rectangle_info(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

print(rectangle_info(2,10))