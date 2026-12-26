"""Exercise 3: Compute the factorial of a non-negative integer using a loop."""


def factorial(n: int) -> int:
    """Return n! for n >= 0."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    num = int(input("Enter a non-negative integer: "))
    print(f"{num}! = {factorial(num)}")
