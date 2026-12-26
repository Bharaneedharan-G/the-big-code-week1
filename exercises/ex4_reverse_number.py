"""Exercise 4: Reverse the digits of a positive integer using a while loop."""


def reverse_number(n: int) -> int:
    """Return the integer with its digits reversed (for n >= 0)."""
    reversed_num = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        reversed_num = reversed_num * 10 + digit
        temp //= 10
    return reversed_num


if __name__ == "__main__":
    num = int(input("Enter a positive integer: "))
    print("Reversed number:", reverse_number(num))
