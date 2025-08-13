# The purpose of this code is to compute the test average, determine a letter grade, and drop the lowest grade and average of 3 grades.




# input:
sName = input("What is the name of the person that we are calculating the grades for?: ")
iTest1 = int(input("Test 1 : "))
iTest2 = int(input("Test 2 : "))
iTest3 = int(input("Test 3 : "))
iTest4 = int(input("Test 4 : "))
sDrop = input("Do you wish to drop the Lowest Grade Y or N? ")

if iTest1 <= 0 or iTest2 <= 0 or iTest3 <= 0 or iTest4 <= 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

if sDrop != "Y" and sDrop != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit


iDivision = 4  # represents the number of tests
iLowest = 0 # represents the lowest grade
if sDrop == "Y":
    iDivision = 3 # represents the number of tests after dropping the fourth test.
    if iTest1 < iTest2 and iTest1 < iTest3 and iTest1 < iTest4:
        iLowest = iTest1

    elif iTest2 < iTest3 and iTest2 < iTest4:
        iLowest = iTest2

    elif iTest3 < iTest4:
        iLowest = iTest3

    else:
        iLowest = iTest4

fAverage = float((iTest1 + iTest2 + iTest3 + iTest4 - iLowest)/iDivision)

# Grade in Letters
if fAverage >= 97.0:
    sGrade = "A+"
elif fAverage >= 94.0:
    sGrade = "A"
elif fAverage >= 90.0:
    sGrade = "A-"
elif fAverage >= 87.0:
    sGrade = "B+"
elif fAverage >= 84.0:
    sGrade = "B"
elif fAverage >= 80.0:
    sGrade = "B-"
elif fAverage >= 77.0:
    sGrade = "C+"
elif fAverage >= 74.0:
    sGrade = "C"
elif fAverage >= 70.0:
    sGrade = "C-"
elif fAverage >= 67.0:
    sGrade = "D+"
elif fAverage >= 64.0:
    sGrade = "D"
elif fAverage >= 60.0:
    sGrade = "D-"
else:
    sGrade = "F"
print(f"{sName} test average is: {fAverage:,.1f}")
print(f"Letter Grade for the test is: {sGrade} ")
