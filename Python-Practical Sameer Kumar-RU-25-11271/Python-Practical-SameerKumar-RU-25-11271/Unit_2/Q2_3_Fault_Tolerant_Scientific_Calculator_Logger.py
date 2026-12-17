# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 2 - Python Collections, Modules & Functions
# Question    : 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when the square root of a negative number is requested."""

    def __init__(self, value):
        super().__init__(f"Cannot take the square root of a negative number ({value}).")


history = []  # in-memory history of valid calculations
stats = {"attempts": 0, "success": 0, "failed": 0}


# ---------- operation functions ----------
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b


def divide(a, b):
    return a / b  # raises ZeroDivisionError


def power(a, b):
    return math.pow(a, b)  # raises OverflowError for huge results


def square_root(a):
    if a < 0:
        raise NegativeSqrtError(a)
    return math.sqrt(a)


def logarithm(a, base=None):
    return math.log(a) if base is None else math.log(a, base)  # ValueError if a <= 0


def sine(deg): return math.sin(math.radians(deg))
def cosine(deg): return math.cos(math.radians(deg))
def tangent(deg): return math.tan(math.radians(deg))


def read_num(prompt):
    return float(input(prompt))  # raises ValueError for bad input


MENU = """
===== SCIENTIFIC CALCULATOR =====
 1. Add          2. Subtract     3. Multiply     4. Divide
 5. Power        6. Square root  7. Logarithm    8. sin (deg)
 9. cos (deg)   10. tan (deg)   11. Show history  0. Exit"""


def main():
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Calculator closed.")
            break
        if choice == "11":
            print("\n--- Calculation history ---")
            if not history:
                print("(empty)")
            for i, (expr, res) in enumerate(history, 1):
                print(f"{i}. {expr} = {res}")
            continue
        if choice not in {str(i) for i in range(1, 11)}:
            print("Invalid option.")
            continue

        stats["attempts"] += 1
        ok = False
        try:
            if choice in {"1", "2", "3", "4", "5"}:
                a, b = read_num("First number : "), read_num("Second number: ")
                op = {"1": ("+", add), "2": ("-", subtract), "3": ("*", multiply),
                      "4": ("/", divide), "5": ("^", power)}[choice]
                result = op[1](a, b)
                expr = f"{a} {op[0]} {b}"
            elif choice == "6":
                a = read_num("Number: ")
                result, expr = square_root(a), f"sqrt({a})"
            elif choice == "7":
                a = read_num("Number: ")
                base_txt = input("Base (press Enter for natural log): ").strip()
                if base_txt:
                    base = float(base_txt)
                    result, expr = logarithm(a, base), f"log base {base} of {a}"
                else:
                    result, expr = logarithm(a), f"ln({a})"
            else:
                a = read_num("Angle in degrees: ")
                fn, name = {"8": (sine, "sin"), "9": (cosine, "cos"), "10": (tangent, "tan")}[choice]
                result, expr = fn(a), f"{name}({a})"
        except ValueError as e:
            print(f"[ValueError] Invalid input or math domain error: {e}")
        except ZeroDivisionError:
            print("[ZeroDivisionError] Division by zero is not allowed.")
        except OverflowError:
            print("[OverflowError] The result is too large to compute.")
        except NegativeSqrtError as e:
            print(f"[NegativeSqrtError] {e}")
        else:
            result = round(result, 6)
            print(f"Result: {expr} = {result}")
            history.append((expr, result))
            ok = True
        finally:
            stats["success" if ok else "failed"] += 1
            print(f"[AUDIT] Attempts: {stats['attempts']} | Successful: {stats['success']} | "
                  f"Failed: {stats['failed']} | Last status: {'OK' if ok else 'ERROR'}")


if __name__ == "__main__":
    main()
