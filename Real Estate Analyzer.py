# The purpose of this code is design a sales analyzer for real estate sales.



def main():
    sales = []

    while True:
        fSales_price = getFloatInput("Enter the property Sales Value: ")
        sales.append(fSales_price)

        while True:
            try:
                another = input("Enter another value Y or N: ").strip().lower()
                if another != "y" and another != "n":
                    continue
                break
            except ValueError:
                print("Enter another value Y or N")

        if another == "n":
                break
    sales.sort()
    count = 1
    for fValue in sales:
        print(f"Property {count}    ${fValue:.2f}")
        count += 1

    # Calculation:

    minValue = min(sales)
    maxValue = max(sales)
    total = sum(sales)
    average = total / len(sales)
    median = getMedian(sales)
    commission = total * 0.03

    # OutPut:
    print(f"Minimum:        $ {minValue:10,.2f}")
    print(f"Maximum:        $ {maxValue:10,.2f}")
    print(f"Total:          $ {total:10,.2f}")
    print(f"Average:        $ {average:10,.2f}")
    print(f"Median:         $ {median:10,.2f}")
    print(f"Commission:     $ {commission:10,.2f}")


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


def getMedian(list_entries):

    x = len(list_entries)
    if x == 0:
        return None

    divide = x // 2
    if x % 2 == 1:
        return list_entries[divide]

    else:
        return (list_entries[divide - 1] + list_entries[divide]) /2

main()
