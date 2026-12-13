#Kason Bui
#Paint Estimator
#I liked the complexity and involvement of multiple different requirements needed to complete the assignment.
#I struggled most learning about how to use functions and how it works.
#A function is a local area or set of codes that is applicable to another area of code.
#To use a function, we must define it with a name and add some codes as well as to be able to call the function.
#We should code functions because it simplifies and optimizes many areas of repeated coding as well as gather data which wont interfere with other parts of the program.

#the main function
def main():
    #Data validation for non-zero & non-negative numerical values
    while True:
        try:
            enterWallSpaceKB = float(input("Enter wall space in square feet: "))
            if enterWallSpaceKB > 0:
                break
            else:
                print("Error")
        except ValueError:
            print("Error")
    while True:
        try:
            enterGallonPriceKB = float(input("Enter paint price per gallon: "))
            if enterGallonPriceKB > 0:
                break
            else:
                print("Error")
        except ValueError:
            print("Error")
    while True:
        try:
            enterFeetPerGallonKB = int(input("Enter feet per gallon: "))
            if enterFeetPerGallonKB > 0:
                break
            else:
                print("Error")
        except ValueError:
            print("Error")
    while True:
        try:
            enterLaborHoursKB = float(input("How many labor hours per gallon: "))
            if enterLaborHoursKB > 0:
                break
            else:
                print("Error")
        except ValueError:
            print("Error")
    while True:
        try:
            enterLaborChargeKB = float(input("Labor charge per hour: "))
            if enterLaborChargeKB > 0:
                break
            else:
                print("Error")
        except ValueError:
            print("Error")
    #Data validation for string/state input
    while True:
        try:
            taxRateKB = 0
            stateJobKB = input("State job is in: ")
            if stateJobKB == "CT":
                taxRateKB = 0.06
                break
            elif stateJobKB == "MA":
                taxRateKB = 0.0625
                break
            elif stateJobKB == "ME":
                taxRateKB = 0.085
                break
            elif stateJobKB == "NH":
                taxRateKB = 0.0
                break
            elif stateJobKB == "RI":
                taxRateKB = 0.07
                break
            elif stateJobKB == "VT":
                taxRateKB = 0.06
                break
            else:
                print("Error")
        except ValueError:
            print("Error")

    #Calls the functions with the given values
    totalGallonsKB = getGallonsOfPaint(enterWallSpaceKB, enterFeetPerGallonKB)
    totalGallonsPriceKB = getPaintCost(enterWallSpaceKB, enterFeetPerGallonKB, enterGallonPriceKB)
    totalLaborHoursKB = getLaborHours(enterWallSpaceKB, enterFeetPerGallonKB, enterLaborHoursKB)
    totalLaborPriceKB = getLaborCost(enterWallSpaceKB, enterFeetPerGallonKB, enterLaborHoursKB, enterLaborChargeKB)
    totalSalesTaxKB = getSalesTax(enterWallSpaceKB, enterFeetPerGallonKB, enterGallonPriceKB, enterLaborHoursKB, enterLaborChargeKB, taxRateKB)
    totalCostPriceKB = showCostEstimate(enterWallSpaceKB, enterFeetPerGallonKB, enterGallonPriceKB, enterLaborHoursKB, enterLaborChargeKB, taxRateKB)

    #Prints the final and end statements
    print(f"Gallons of Paint: {totalGallonsKB}")
    print(f"Hours of labor: {totalLaborHoursKB}")
    print(f"Paint Charges: ${totalGallonsPriceKB:,.2f}")
    print(f"Labor Charges: ${totalLaborPriceKB:,.2f}")
    print(f"Tax: ${totalSalesTaxKB:,.2f}")
    print(f"Total cost: ${totalCostPriceKB:,.2f}")

def getGallonsOfPaint(enterWallSpaceKB, enterFeetPerGallonKB):
    #Creates a variable to count how many gallons of paint is needed.
    compareKB = enterFeetPerGallonKB
    counterKB = 1
    while compareKB < enterWallSpaceKB:
        compareKB = compareKB + enterFeetPerGallonKB
        counterKB += 1
        if compareKB >= enterWallSpaceKB:
            break
    resultKB = counterKB
    return resultKB

def getLaborHours(enterWallSpaceKB, enterFeetPerGallonKB, enterLaborHoursKB):
    #Requires gallons of paint needed and hours to calculate hours of labor needed per gallon.
    compareKB = enterFeetPerGallonKB
    counterKB = 1
    while compareKB < enterWallSpaceKB:
        compareKB = compareKB + enterFeetPerGallonKB
        counterKB += 1
        if compareKB >= enterWallSpaceKB:
            counterKB *= enterLaborHoursKB
            break
    resultKB = counterKB
    return resultKB

def getLaborCost(enterWallSpaceKB, enterFeetPerGallonKB, enterLaborHoursKB, enterLaborChargeKB):
    #Calculates cost for amount of labor hours needed
    compareKB = enterFeetPerGallonKB
    counterKB = 1
    while compareKB < enterWallSpaceKB:
        compareKB = compareKB + enterFeetPerGallonKB
        counterKB += 1
        if compareKB >= enterWallSpaceKB:
            counterKB *= enterLaborHoursKB * enterLaborChargeKB
            break
    resultKB = counterKB
    return resultKB

def getPaintCost(enterWallSpaceKB, enterFeetPerGallonKB, enterGallonPriceKB):
    #Calculates the paint cost that is needed
    compareKB = enterFeetPerGallonKB
    counterKB = 1
    while compareKB < enterWallSpaceKB:
        compareKB = compareKB + enterFeetPerGallonKB
        counterKB += 1
        if compareKB >= enterWallSpaceKB:
            counterKB *= enterGallonPriceKB
            break
    resultKB = counterKB
    return resultKB

def getSalesTax(enterWallSpaceKB, enterFeetPerGallonKB, enterGallonPriceKB, enterLaborHoursKB, enterLaborChargeKB, taxRateKB):
    #Calculates total cost of labor cost and paint cost and applies the tax rate
    compareKB = enterFeetPerGallonKB
    counterKB = 1
    while compareKB < enterWallSpaceKB:
        compareKB = compareKB + enterFeetPerGallonKB
        counterKB += 1
        if compareKB >= enterWallSpaceKB:
            counterKB = (counterKB * enterLaborHoursKB * enterLaborChargeKB) + (counterKB * enterGallonPriceKB)
            taxPriceKB = counterKB * taxRateKB
            break
    resultKB = taxPriceKB
    return resultKB

def showCostEstimate(enterWallSpaceKB, enterFeetPerGallonKB, enterGallonPriceKB, enterLaborHoursKB, enterLaborChargeKB, taxRateKB):
    #Shows total cost of combined price and tax cost
    compareKB = enterFeetPerGallonKB
    counterKB = 1
    while compareKB < enterWallSpaceKB:
        compareKB = compareKB + enterFeetPerGallonKB
        counterKB += 1
        if compareKB >= enterWallSpaceKB:
            counterKB = (counterKB * enterLaborHoursKB * enterLaborChargeKB) + (counterKB * enterGallonPriceKB)
            taxPriceKB = counterKB * taxRateKB
            totalCostKB = counterKB + taxPriceKB
            break
    resultKB = totalCostKB
    return resultKB

main()













