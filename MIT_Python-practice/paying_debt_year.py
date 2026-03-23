#Test Case 2:
balance = 3329
annualInterestRate = 0.2

monthlyInterestRate = annualInterestRate / 12.0 #So this matches the instructions exactly
originalBalance = balance #Start from the original balance again

payment = 10 #Payment must be a multiple of $10.

while True: #This is to Keep trying payment amounts until one works
    balance = originalBalance #Every time we try a new payment, we reset the balance

    for month in range(12): #This simulates one year
        unpaidBalance = balance - payment #Subtract payment
        balance = unpaidBalance + (monthlyInterestRate * unpaidBalance) #Add interest

    if balance <= 0: #Check If Paid Off. If balance is zero or negative after 12 months: We found the correct payment
        break
    else:
        payment += 10 #Otherwise Increase Payment

print("Lowest Payment:", payment)