# The purpose of this code is to calculate the Future Value.


# Input :
fPresent_value = float(input("Enter the starting principal: "))
fInterest = float(input("Enter the annual interest rate: ")) / 100
iCompounding = int(input("How many times per year is the interest compounded? "))
iPeriods = int(input("For how many years will the account earn interest? "))

# Calculation:
Future_Value = fPresent_value * (1 + (fInterest / iCompounding) ) ** (iCompounding * iPeriods)

# Output :
print(f"At the end of {iPeriods} years you will have $ {Future_Value:,.2f}")


