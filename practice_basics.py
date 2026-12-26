"""Beginner practice: variables, data types, and input/output for Domain 2."""


def demonstrate_variables() -> None:
    """Display examples of int, float, str, and bool variables."""
    whole_number = 42
    decimal_value = 3.14
    language = "Python"
    is_ready = True

    print("int   :", whole_number)
    print("float :", decimal_value)
    print("str   :", language)
    print("bool  :", is_ready)


def add_two_numbers() -> None:
    """Take two numbers from the user and print their sum."""
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    print("Sum:", first + second)


if __name__ == "__main__":
    demonstrate_variables()
    add_two_numbers()
