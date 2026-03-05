from quick_calc.calculator import Calculator

calc = Calculator()

print("Welcome to Quick-Calc!")
print("-" * 25)

num1 = float(input("First number: "))
num2 = float(input("Second number: "))

print("\nOperations: + | - | * | / | C (clear)")
op = input("Pick one: ").strip()

if op == "+":
    print(f"\n{num1} + {num2} = {calc.add(num1, num2)}")

elif op == "-":
    print(f"\n{num1} - {num2} = {calc.subtract(num1, num2)}")

elif op == "*":
    print(f"\n{num1} * {num2} = {calc.multiply(num1, num2)}")

elif op == "/":
    try:
        print(f"\n{num1} / {num2} = {calc.divide(num1, num2)}")
    except ValueError:
        print("\nOops! Can't divide by zero.")

elif op.upper() == "C":
    calc.clear()
    print("\nCleared! Everything is back to zero.")

else:
    print("\nDidn't recognise that operation, try again.")