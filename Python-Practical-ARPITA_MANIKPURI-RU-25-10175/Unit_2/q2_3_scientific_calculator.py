# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when a square root of a negative number is requested."""

history = []   # in-memory log of valid calculations

def calculate(op, a=None, b=None):
    status = "FAILED"
    try:
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = a / b
        elif op == "^":
            result = math.pow(a, b)
        elif op == "sqrt":
            if a < 0:
                raise NegativeSqrtError(f"Cannot take square root of negative number {a}")
            result = math.sqrt(a)
        elif op == "log":
            result = math.log(a, b) if b else math.log(a)
        elif op == "sin":
            result = math.sin(math.radians(a))
        elif op == "cos":
            result = math.cos(math.radians(a))
        elif op == "tan":
            result = math.tan(math.radians(a))
        else:
            raise ValueError(f"Unknown operation '{op}'")
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except NegativeSqrtError as e:
        print(f"Error: {e}")
    except OverflowError:
        print("Error: result is too large to represent.")
    except ValueError as e:
        print(f"Error: invalid input ({e}).")
    else:
        status = "OK"
        history.append((op, a, b, result))
        print(f"Result: {result}")
        return result
    finally:
        print(f"[audit] operation={op} status={status} valid_entries={len(history)}")
    return None

def read_number(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Error: not a number.")
        return None

def main():
    print("Operations: + - * / ^ sqrt log sin cos tan   (type 'exit' to quit)")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "exit":
            break
        if op in ("sqrt", "sin", "cos", "tan"):
            a = read_number("Value: ")
            if a is not None:
                calculate(op, a)
        else:
            a = read_number("First number: ")
            b = read_number("Second number: ")
            if a is not None and b is not None:
                calculate(op, a, b)

    print("\n--- Calculation history ---")
    for op, a, b, r in history:
        print(f"{a} {op} {b} = {r}" if b is not None else f"{op}({a}) = {r}")

if __name__ == "__main__":
    main()
