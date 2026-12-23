import math

while True:
    print("========================================")
    print("Welcome to the Calculator App")
    print("========================================")
    print(" ")

    num1 = float(input("Enter 1st Number: "))
    print("----")
    op = input("Enter an operation (+, -, *, /, %, **, sqrt): ")
    print("----")

    if op not in ("+", "-", "*", "/", "%", "**", "sqrt"):
        print("Not a valid operation!")
        pass

    elif op == "sqrt":
        if num1 < 0:
            print("Cannot take Square Root of a negative number!")
        else:
            print ("Square Root of", num1, "is", math.sqrt(num1))
        pass

    else:
        num2 = float(input("Enter 2nd Number: "))
        print("----")
    
        if op == "+":
            print("Addition of", num1, "and",num2, "is", num1 + num2)
        
        elif op == "-":
            print("Subtraction of", num2, "from", num1, "is", num1 - num2)
        
        elif op == "*":
            print("Multiplication of", num1, "and", num2, "is", num1 * num2)
        
        elif op == "/":
            if num2 == 0:
                print("Cannot Divide by zero!")
            else:
                print("Division of", num1, "with", num2, "is", num1 / num2)
            
        elif op == "%":
            if num2 == 0:
                print("Cannot Divide by zero!")
            else:
                print("Remainder when dividing", num1, "and", num2, "is", num1 % num2)
            
        elif op == "**":
            print(num1, "raised to", num2, "is", num1 ** num2)
        
    print(" ")
    print("========================================")   
    print("Thank You for using the Calculator App")
    print("========================================")
    print(" ")
