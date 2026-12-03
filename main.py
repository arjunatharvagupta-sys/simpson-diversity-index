"""Simpson's diversity index calculator.

Enter a community's total population and its species counts to get Simpson's
index, D = sum((n / N) ** 2), and the diversity index 1 - D. A value near 1
means a very even community; near 0 means one species dominates.

Run with: python main.py
"""


def read_int(prompt):
    """Read a non-negative whole number from the user."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value < 0:
            print("Please enter a non-negative number.")
            continue
        return value


def main():
    total = read_int("What is the total number of individuals in the ecosystem?\n")
    if total == 0:
        print("An ecosystem needs at least one individual.")
        return

    species_count = read_int("What is the number of species?\n")
    if species_count == 0:
        print("An ecosystem needs at least one species.")
        return

    proportions = []
    for i in range(species_count):
        n = read_int(f"How many individuals are there in species {i + 1}?\n")
        proportions.append(n / total)

    simpson_index = sum(p ** 2 for p in proportions)
    print(f"\nSimpson's index (D):         {simpson_index:.4f}")
    print(f"Simpson's diversity (1 - D): {1 - simpson_index:.4f}")


if __name__ == "__main__":
    main()
