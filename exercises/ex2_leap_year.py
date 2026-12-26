"""Exercise 2: Check whether a given year is a leap year."""


def is_leap_year(year: int) -> bool:
    """Return True if year is a leap year, False otherwise."""
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False


if __name__ == "__main__":
    yr = int(input("Enter a year: "))
    if is_leap_year(yr):
        print(f"{yr} is a leap year.")
    else:
        print(f"{yr} is not a leap year.")
