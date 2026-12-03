# Simpson's Diversity Index

A small command-line calculator for Simpson's diversity index — the standard measure of how evenly individuals are spread across the species in an ecosystem.

You give it a community, it gives you a number between 0 and 1.

## Run it

No dependencies beyond the Python standard library:

```bash
python main.py
```

```
What is the total number of individuals in the ecosystem?
20
What is the number of species?
3
How many individuals are there in species 1?
10
How many individuals are there in species 2?
6
How many individuals are there in species 3?
4

Simpson's index (D):         0.3800
Simpson's diversity (1 - D): 0.6200
```

## The math

For a community with `N` individuals split across species with counts `n₁ … nₛ`:

```
D   = Σ (nᵢ / N)²
1-D = 1 - Σ (nᵢ / N)²
```

`D` is the probability that two individuals drawn at random belong to the same species, so `1 - D` is the probability that they belong to different species. A community where one species takes almost everything scores near 0; a perfectly even community approaches `1 - 1/s`.

## Notes

- Written as a short Python exercise; it intentionally reads from the terminal rather than taking arguments.
- Input is validated, so a stray letter or a negative count won't crash it.
- It began as an eight-line script; this version keeps the same questions and the same math and adds the input checks.
