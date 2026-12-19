import os
"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 1
Question: 1.1 - Menu-Driven Number Theory & Pattern Suite
"""
def prime_factors_and_check(n: int):
    factors = []
    temp = n
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    is_prime = n > 1 and len(factors) == 1 and factors[0] == n
    return is_prime, factors

def is_armstrong(n: int) -> bool:
    digits = [int(ch) for ch in str(abs(n))]
    power = len(digits)
    return sum(d ** power for d in digits) == abs(n)

def is_palindrome(n: int) -> bool:
    s = str(abs(n))
    return s == s[::-1]

def gcd_lcm(a: int, b: int):
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y
    gcd_val = x
    lcm_val = (abs(a * b) // gcd_val) if gcd_val else 0
    return gcd_val, lcm_val

def numeric_pyramid(rows: int):
    lines = []
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        asc = "".join(str(x) for x in range(1, i + 1))
        desc = "".join(str(x) for x in range(i - 1, 0, -1))
        lines.append(spaces + asc + desc)
    return "\n".join(lines)

def main():
    while True:
        print("\n--- Number Theory & Pattern Suite ---")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD & LCM calculation")
        print("4. Numeric pyramid pattern")
        print("5. Future option (placeholder)")
        print("6. Exit")
        choice = input("Enter choice (1-6): ").strip()
        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice. Try again.")
            continue
        if choice == "6":
            break
        if choice == "5":
            pass
            print("Reserved for future feature.")
            continue
        raw = input("Enter integer: ").strip()
        try:
            n = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue
        if choice == "1":
            prime, factors = prime_factors_and_check(n)
            print(f"Prime: {prime}, Factors: {factors}")
        elif choice == "2":
            print(f"Armstrong: {is_armstrong(n)}, Palindrome: {is_palindrome(n)}")
        elif choice == "3":
            try:
                m = int(input("Enter second integer: ").strip())
            except ValueError:
                print("Invalid second integer.")
                continue
            g, l = gcd_lcm(n, m)
            print(f"GCD: {g}, LCM: {l}")
        elif choice == "4":
            if n <= 0:
                print("Rows must be positive.")
                continue
            print(numeric_pyramid(n))

if __name__ == "__main__":
    if os.environ.get("RUN_DEMO") == "1":
        print("Prime(29):", prime_factors_and_check(29))
        print("Armstrong(153):", is_armstrong(153), "Palindrome(121):", is_palindrome(121))
        print("GCD/LCM(12, 18):", gcd_lcm(12, 18))
        print(numeric_pyramid(4))
    else:
        main()
