#The purpose of this code is to compute what the money will be worth at teh end of the term.
# Ahmad Monim
# 7/18/2025
# Compound Interest with Loops

# Deposit

while True:
    try:
        fDeposit = float(input("What is the Original Deposit (Positive Value) : "))
        if fDeposit <= 0:
            print("Input must a positive numeric value")
            continue
        break
    except ValueError:
        print("Input must a positive numeric value")
# Interest
while True:
    try:
        fInterest = float(input("What is the Interest Rate ( Positive Value) : "))
        if fInterest <= 0:
            print("Input must a positive numeric value")
            continue
        break
    except ValueError:
        print("Input must a positive numeric value")
# Monthly Interest Calculation
fMonthly_interest = (fInterest/12)/100


# Number of Months
while True:
    try:
        iMonths = int(input("What is the number of Months (Positive Value) : "))
        if iMonths <= 0:
            print("Input must a positive numeric value")
            continue
        break
    except ValueError:
        print("Input must a positive numeric value")
# The Goal amount by the end of the term
while True:
    try:
        fGoal = float(input("What is the Goal Amount (Can enter 0 but not negative) : "))
        if fGoal < 0:
            print("Input must 0 or greater")
            continue
        break
    except ValueError:
        print("Input must 0 or greater")
# Showing every month's value with the interest
fTempDeposit = fDeposit
for iMonth1 in range(1,iMonths + 1):
    fInterest_for_the_month = fTempDeposit * fMonthly_interest
    fTempDeposit += fInterest_for_the_month
    print(f"Month {iMonth1}: \t Account Balance is : ${fTempDeposit:10,.2f}")

# Comparing the deposit to the goal
fIgoal = 0
fprincipal = fDeposit
while fprincipal < fGoal:
    fInterest_for_the_month = fprincipal * fMonthly_interest
    fprincipal += fInterest_for_the_month
    fIgoal += 1
if fGoal == 0:
    fIgoal = 0

# How many months will take to reach the goal?
print(f"It will take: {fIgoal} months to reach the goal of $ {fGoal}")




