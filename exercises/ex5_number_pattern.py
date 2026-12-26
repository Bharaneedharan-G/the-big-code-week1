"""Exercise 5: Print a right-angled number triangle pattern using nested loops."""


def print_number_pattern(rows: int) -> None:
    """Print 1 to row_num on each line up to rows."""
    for i in range(1, rows + 1):
        line = " ".join(str(j) for j in range(1, i + 1))
        print(line)


if __name__ == "__main__":
    r = int(input("Enter number of rows: "))
    print_number_pattern(r)
