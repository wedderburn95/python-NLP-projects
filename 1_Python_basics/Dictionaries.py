

#Dictionaries - Exercise #5
#Create a new dictionary called Price_list that contains the first five meals of the Menu dictionary as keys and assign the following five values as prices (assumed in dollars): 10, 5, 8, 12, 5. Start by Price_list = {}.

Menu = {'meal_1':'Spaghetti', 'meal_2':'Fries', 'meal_3':'Cheeseburger', 'meal_4':'Lasagna', 'meal_5':'Soup'}
Price_list = {}
Price_list['Spaghetti'] = 10
Price_list['Fries'] = 5
Price_list['Cheeseburger'] = 8
Price_list['Lasagna'] = 12
Price_list['Soup'] = 5


#Dictionaries - Exercise #6
#Use the print() function and the .get() method to check the price of the Spaghetti in the Price_list.
Price_list = {'Cheeseburger': 8, 'Fries': 5, 'Lasagna': 12, 'Soup': 5, 'Spaghetti': 10}
print(Price_list.get('Spaghetti'))