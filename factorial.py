def factorial_iterative(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

def factorial_list(limit):
    return [factorial_iterative(i) for i in range(limit)]

if __name__ == "__main__":
    n = 5
    print(f"{n}! (iterative) = {factorial_iterative(n)}")
    print(f"{n}! (recursive) = {factorial_recursive(n)}")
    print(f"\nFactorials from 0 to 10: {factorial_list(11)}")