from quick_calc.calculator import Calculator

calc = Calculator()

number1 = float(input("Enter First Number: "))
number2 = float(input("Enter Second Number: "))

operation = input("\nWhat operation do you want to perform (+, -, *, /, C)? ")

if operation == "+":
    result = calc.add(number1, number2)
    print("Result:", result)

elif operation == "-":
    result = calc.subtract(number1, number2)
    print("Result:", result)

elif operation == "*":
    result = calc.multiply(number1, number2)
    print("Result:", result)

elif operation == "/":
    try:
        result = calc.divide(number1, number2)
        print("Result:", result)
    except ValueError as e:
        print(e)

elif operation.upper() == "C":
    result = calc.clear()
    print("Calculator cleared. Result:", result)

else:
    print("Invalid operation selected.")