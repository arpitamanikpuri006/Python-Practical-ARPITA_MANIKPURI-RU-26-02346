# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def read_int(prompt):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_armstrong(n):
    digits = str(abs(n))
    k = len(digits)
    return sum(int(d) ** k for d in digits) == abs(n)

def is_palindrome(n):
    s = str(abs(n))
    return s == s[::-1]

def gcd_lcm(a, b):
    a, b = abs(a), abs(b)
    x, y = a, b
    while y:
        x, y = y, x % y          # Euclidean algorithm
    gcd = x
    lcm = (a * b) // gcd if gcd else 0
    return gcd, lcm

def pyramid(rows):
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("6. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            n = read_int("Enter a number: ")
            if n < 2:
                print("Prime factors are defined for n >= 2.")
                continue
            print("Prime factors:", prime_factors(n))
            print(f"{n} is {'prime' if is_prime(n) else 'not prime'}")
        elif choice == "2":
            n = read_int("Enter a number: ")
            print(f"Armstrong: {is_armstrong(n)}")
            print(f"Palindrome: {is_palindrome(n)}")
        elif choice == "3":
            a = read_int("Enter first number: ")
            b = read_int("Enter second number: ")
            g, l = gcd_lcm(a, b)
            print(f"GCD = {g}, LCM = {l}")
        elif choice == "4":
            pyramid(read_int("Enter number of rows: "))
        elif choice == "5":
            pass  # placeholder for a future option
        elif choice == "6":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
            continue

if __name__ == "__main__":
    main()
