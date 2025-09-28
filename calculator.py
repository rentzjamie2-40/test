def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(a, b):
    return a ** b

def calculate(expression):
    try:
        return eval(expression)
    except:
        return "Invalid expression"

def calculator_menu():
    operations = {
        '1': ('Addition', add),
        '2': ('Subtraction', subtract),
        '3': ('Multiplication', multiply),
        '4': ('Division', divide),
        '5': ('Power', power)
    }

    return operations

if __name__ == "__main__":
    print("Basic calculations:")
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 - 5 = {subtract(10, 5)}")
    print(f"10 * 5 = {multiply(10, 5)}")
    print(f"10 / 5 = {divide(10, 5)}")
    print(f"10 ^ 2 = {power(10, 2)}")

    print("\nExpression evaluation:")
    expressions = ["2 + 3 * 4", "(2 + 3) * 4", "10 / 2 + 3", "2 ** 8"]
    for expr in expressions:
        print(f"{expr} = {calculate(expr)}")