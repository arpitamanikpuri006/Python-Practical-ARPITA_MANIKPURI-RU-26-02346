# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

total_operations = 0          # global counter

def count_op():
    global total_operations
    total_operations += 1

# (a) Recursive functions
def fibonacci(n):
    count_op()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    count_op()
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(lst):
    count_op()
    return 0 if not lst else lst[0] + recursive_sum(lst[1:])

def binary_search(arr, target, lo=0, hi=None):
    count_op()
    if hi is None:
        hi = len(arr) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search(arr, target, mid + 1, hi)
    return binary_search(arr, target, lo, mid - 1)

# (b) Default / keyword arguments and scope
def greet(name, greeting="Hello", punctuation="!"):
    count_op()
    local_msg = f"{greeting}, {name}{punctuation}"   # local scope
    return local_msg

def scope_demo():
    local_var = "I live inside this function"
    print(local_var)
    count_op()

# (c) Data-transformation pipeline
def pipeline(data):
    cleaned = list(filter(lambda x: x >= 0, data))                 # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, cleaned))            # extract evens
    discounted = list(map(lambda x: round(x * 0.90, 2), cleaned))  # 10% discount
    squared = list(map(lambda x: x ** 2, cleaned))                 # squares
    count_op()
    return cleaned, evens, discounted, squared

def main():
    while True:
        print("\n===== Functional Toolkit =====")
        print("1. Recursive functions (Fibonacci, factorial, sum, binary search)")
        print("2. Default/keyword args & scope")
        print("3. Data pipeline (lambda, filter, map)")
        print("4. Show total operations")
        print("5. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            n = int(input("Fibonacci term n: "))
            print("Fibonacci:", fibonacci(n))
            print("Factorial of 5:", factorial(5))
            nums = [4, 1, 7, 3, 9]
            print("Recursive sum of", nums, "=", recursive_sum(nums))
            sorted_nums = sorted(nums)
            target = int(input(f"Search target in {sorted_nums}: "))
            print("Index:", binary_search(sorted_nums, target))
        elif choice == "2":
            print(greet("Ravi"))
            print(greet("Priya", greeting="Good morning", punctuation="."))
            print(greet(name="Arjun", punctuation="?"))
            scope_demo()
        elif choice == "3":
            raw = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
            cleaned, evens, disc, sq = pipeline(raw)
            print("Cleaned (no negatives):", cleaned)
            print("Evens:", evens)
            print("Discounted:", disc)
            print("Squared:", sq)
        elif choice == "4":
            print("Total operations executed:", total_operations)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
