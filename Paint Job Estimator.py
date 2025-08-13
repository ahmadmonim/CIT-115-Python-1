
import math

def main():
    fSquarefeet = getFloatInput("Enter wall space in square feet: ")
    fPaint_price = getFloatInput("Enter paint price per gallon: ")
    fFeet_per_gallon = getFloatInput("Enter feet per gallon: ")
    fLabor_hours_per_gallon = getFloatInput("How many labor hours per gallon? ")
    fLabor_charge_per_hour = getFloatInput("Labor charge per hour: ")
    sState = input("State job is in: ")
    sCustomer_lastname = input("Customer Last Name: ")

    # Calculations:
    iTotalGallons = getGallonsOfPaint(fSquarefeet, fFeet_per_gallon)
    iTotalLaborHours = getLaborHours(fLabor_hours_per_gallon, iTotalGallons)
    fPaintCost =  getPaintCost(iTotalGallons, fPaint_price)
    fLaborCost = getLaborCost(iTotalLaborHours, fLabor_charge_per_hour)
    fTaxRate = getSalesTax(sState)
    fTaxAmount = fTaxRate *(fPaintCost + fLaborCost)
    fTotalCost = fPaintCost + fLaborCost + fTaxAmount
    showCostEstimate(iTotalGallons, iTotalLaborHours, fPaintCost, fLaborCost, fTaxAmount, fTotalCost)


    sFile = sCustomer_lastname + "_PaintJobOutput.txt"
    sFile = open(sFile, "w")
    sFile.write(f"Gallons of Paint: {iTotalGallons:.0f}")
    sFile.write(f"Hours of Labor: {iTotalLaborHours:,.1f}")
    sFile.write(f"Paint Charges: {fPaintCost:.2f}")
    sFile.write(f"Labor Charges: {fLaborCost:.2f}")
    sFile.write(f"Tax: {fTaxAmount:.2f}")
    sFile.write(f"Total Cost: {fTotalCost:.2f}")
    sFile.close()

    sFile_name = sFile

    print(f"File: {sFile_name} 'was created'")

def getFloatInput(sPrompt):
    while True:
      try:
          fValue = float(input(sPrompt))
          if fValue <= 0:
              print("Please Enter a positive Value (Cannot be Zero): ")
              continue
          break
      except ValueError:
          print("Try again enter a valid number")
    return fValue

def getGallonsOfPaint(fSquarefeet, fFeet_per_gallon):
    return math.ceil(fSquarefeet / fFeet_per_gallon)

def getLaborHours(fLabor_hours_per_gallon, iTotalGallons):
    return iTotalGallons * fLabor_hours_per_gallon

def getLaborCost(iTotalLaborHours, fLabor_charge_per_hour):
    return iTotalLaborHours * fLabor_charge_per_hour

def getPaintCost(iTotalGallons, fPaint_price):
    return iTotalGallons * fPaint_price

def getSalesTax(sState):
    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return .0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0

def showCostEstimate(iTotalGallons, iTotalLaborHours, fPaintCost, fLaborCost, fTaxAmount, fTotalCost):
        print(f"Gallons of Paint: {iTotalGallons:.0f}")
        print(f"Hours of Labor: {iTotalLaborHours:,.1f}")
        print(f"Paint Charges: {fPaintCost:.2f}")
        print(f"Labor Charges: {fLaborCost:.2f}")
        print(f"Tax: {fTaxAmount:.2f}")
        print(f"Total Cost: {fTotalCost:.2f}")



main()

