"""Simpson's diversity index calculator.

Enter the total number of individuals in a community, then how many
individuals belong to each species. The script reports Simpson's index

    D = sum((n / N) ** 2)

and the diversity index 1 - D, where N is the total number of individuals
and n is the number of individuals in a species. Values near 1 mean a very
even community; values near 0 mean one species dominates.

Run with: python main.py
"""


def read_int(prompt):
    """Read a non-negative whole number from the user."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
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

    proportions = []
    for i in range(species_count):
        n = read_int(f"How many individuals are there in species {i + 1}?\n")
        if n > total:
            print(f"  {n} is larger than the total population ({total}).")
        proportions.append(n / total)

    counted = sum(proportions)
    if abs(counted - 1) > 1e-9:
        print(f"\nNote: the species counts total {counted:.2f}x the stated population.")

    simpson_index = sum(p ** 2 for p in proportions)
    diversity = 1 - simpson_index
    print(f"\nSimpson's index (D):        {simpson_index:.4f}")
    print(f"Simpson's diversity (1 - D): {diversity:.4f}")


if __name__ == "__main__":
    main()
