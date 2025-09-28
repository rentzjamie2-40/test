def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_primes(limit):
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes

def nth_prime(n):
    count = 0
    num = 2
    while count < n:
        if is_prime(num):
            count += 1
            if count == n:
                return num
        num += 1

if __name__ == "__main__":
    print("Prime numbers up to 50:", generate_primes(50))
    print(f"The 10th prime number is: {nth_prime(10)}")
    print(f"Is 97 prime? {is_prime(97)}")