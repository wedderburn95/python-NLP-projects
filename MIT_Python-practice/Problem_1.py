# Test Case 1: 
balance = 42 
annualInterestRate = 0.2 
monthlyPaymentRate = 0.04

for month in range(12):
    # Calculate minimum monthly payment
    minimumPayment = monthlyPaymentRate * balance
    
    # Subtract payment from balance
    unpaidBalance = balance - minimumPayment
    
    # Add monthly interest
    balance = unpaidBalance + (annualInterestRate / 12.0) * unpaidBalance

# Print remaining balance rounded to 2 decimals
print("Remaining balance:", round(balance, 2))