"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 2
Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger
"""
import math

class NegativeSqrtError(ValueError):
    """Raised when square root or log is attempted on a non-positive/negative domain."""

def compute(op: str, a: float, b: float = 0.0) -> float:
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    if op == "pow":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of negative number is not allowed.")
        return math.sqrt(a)
    if op == "log":
        if a <= 0:
            raise NegativeSqrtError("Logarithm requires a positive number.")
        return math.log10(a)
    if op == "sin":
        return math.sin(math.radians(a))
    raise ValueError(f"Unsupported operation: {op}")

def main():
    history = []
    operations = [
        ("add", 12, 8),
        ("sqrt", 144, 0),
        ("div", 10, 0),
        ("sqrt", -4, 0),
        ("log", 1000, 0),
        ("sin", 30, 0),
    ]
    for op, a, b in operations:
        status = "AUDIT: OK"
        try:
            result = compute(op, a, b)
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as exc:
            status = f"AUDIT: FAIL ({type(exc).__name__}: {exc})"
            print(f"[{op}] Error: {exc}")
        else:
            history.append({"op": op, "a": a, "b": b, "result": round(result, 4)})
            print(f"[{op}] Result: {result:.4f}")
        finally:
            print(f"  -> {status}")
    print("History count:", len(history))

if __name__ == "__main__":
    main()
