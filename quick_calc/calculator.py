class Calculator:

    # addition
    def add(self, a, b):
        return a + b

    # subtraction
    def subtract(self, a, b):
        return a - b

    # multiplication
    def multiply(self, a, b):
        return a * b

    # division
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division by zero is not allowed")
        return a / b

    # clear result
    def clear(self):
        return 0