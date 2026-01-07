from math import sqrt
from datetime import datetime

def updateLog(logEntry):
    time = str(datetime.now())
    logEntry = time[:19] + " - " + logEntry + "\n" 
    logFile = open("Calculator Log.txt","a")
    logFile.write(logEntry)
    logFile.close()
    print(logEntry)

def average():
    numbers = []
    total = 0
    num = ""
    while num != "x":
        num = input("Enter a number or press x to finish")
        if num.isdigit():
            num = float(num)
            numbers.append(num)
            total = total + num
    numOfValues = len(numbers)
    mean = total/numOfValues
    updateLog("The average of " + str(numbers) + " is " + str(mean))
    
def sort(listToSort):
    for n in range(len(listToSort) - 1, 0, -1):
        swapped = False  
        for i in range(n):
            if listToSort[i] > listToSort[i + 1]:
                listToSort[i], listToSort[i + 1] = listToSort[i + 1], listToSort[i]
                swapped = True
        if not swapped:
            break
    return listToSort

def circles():
    pi = 3.1415926535
    radius = float(input("Enter the radius of a circle: "))
    area = pi*radius**2
    circum = 2*pi*radius
    updateLog("A circle with a radius of " + str(radius) + " has an area of " + str(area) + " and a circumference of " + str(circum))

def pythag():
    print("Enter the lengths of the two perpendicular sides of a right angled triangle (a and b)")
    a = float(input("a: "))
    b = float(input("b: "))
    c = sqrt(a**2+b**2)
    updateLog("The length of the hypotenuse when the other two sides are " + str(a) + " and " + str(b) + " is " + str(c))

def add():
    print("Enter the numbers you would like to add")
    Num1 = int(input("Number 1: "))
    Num2 = int(input("Number 2: "))
    Num3 = (Num1 + Num2)
    updateLog("Your new number is " + str(Num3))

def subtract():
    print("Enter the numbers you would like to subtract")
    Num1 = int(input("Number 1: "))
    Num2 = int(input("Number 2: "))
    Num3 = (Num1 - Num2)
    updateLog("Your new number is " + str(Num3))

def divide():
    print("Entr the numbers you would like to divide")
    Num1 = int(input("Number 1: "))
    Num2 = int(input("Number 2: "))
    Num3 = (Num1 / Num2)
    updateLog("Your new number is " + str(Num3))

def multiply():
    print("Enter the numbers you would like to multiply")
    Num1 = int(input("Number 1:"))
    Num2 = int(input("Number 2 :"))
    Num3 = (Num1 * Num2)
    updateLog("Your new number is " + str(Num3))

def showLogs():
    try:
        logFile = open("Calculator Log.txt", "r")
        print("\n--- Previous Calculations ---")
        print(logFile.read())
        logFile.close()
        print("-----------------------------\n")
    except FileNotFoundError:
        print("\nNo previous calculations found.\n")

def average():
    numbers = []
    total = 0
    num = ""
    while num != "x":
        num = input("Enter a number or press x to finish: ")
        if num.lower() == "x":
            break
        try:
            val = float(num)
            numbers.append(val)
            total += val
        except ValueError:
            print("Invalid input. Please enter a number.")
    if not numbers:
        print("No numbers entered.")
        return
    sorted_nums = sort(numbers)
    numOfValues = len(numbers)
    mean = total / numOfValues
    if numOfValues % 2 == 0:
        median = (sorted_nums[numOfValues // 2 - 1] + sorted_nums[numOfValues // 2]) / 2
    else:
        median = sorted_nums[numOfValues // 2]
    num_range = sorted_nums[-1] - sorted_nums[0]
    frequency = {}
    for n in sorted_nums:
        frequency[n] = frequency.get(n, 0) + 1
    max_freq = max(frequency.values())
    modes = [key for key, val in frequency.items() if val == max_freq]
    if len(modes) == len(numbers):
        mode_result = "No unique mode"
    else:
        mode_result = str(modes)
    result_str = (f"Data: {sorted_nums} | Mean: {mean:.2f} | "
                  f"Median: {median} | Mode: {mode_result} | Range: {num_range}")
    updateLog(result_str)
    
def menu():
    choice = ""
    while choice != "0":    
        print("""
        Select the operation you wish to perform:

        1. Average
        2. Circles
        3. Pythagorus
        4. Add
        5. Subtract
        6. Divide
        7. Multiply
        8. Averages
        
        9. Show prv calcs
        0. Quit""")
        choice = input(": ")
        
        match choice:
            case "0":
                print("Goodbye!")
            case "1":
                average()
            case "2":
                circles()
            case "3":
                pythag()
            case "4":
                add()
            case "5":
                subtract()
            case "6":
                divide()
            case "7":
                multiply()
            case "8":
                average()
            case "9":
                showLogs()
            case _:
                print("Invalid input please choose again:")   

menu()
