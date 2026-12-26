"""Exercise 1: Find the largest among three numbers using conditionals."""


def find_largest(a: float, b: float, c: float) -> float:
    """Return the largest of three numbers."""
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c


if __name__ == "__main__":
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))
    n3 = float(input("Enter third number: "))
    print("Largest number is:", find_largest(n1, n2, n3))
