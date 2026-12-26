"""The rectangles of MORPH_SPACETIME_MATRIX_A's definition, for each barrel (26 December 2026).

The definition (exchange/MORPH_SPACETIME_Subproject_Status_Paper_20261218.md, section 5.1, the owner's): the numbers
1 to n are filled row by row, left to right, into the smallest rectangle that holds them, no row or column removable.
So a shape of r rows and c columns counts when c is the least width that holds n in r rows, and r is the least
height that holds n in c columns. No draw is read: this is arithmetic on n alone.
Run: python3 -I -B layouts.py
"""
from math import ceil

def shapes(n):
    found = []
    for rows in range(1, n + 1):
        cols = ceil(n / rows)
        if ceil(n / cols) == rows:
            found.append((rows, cols))
    return found

for name, n in (("POWERBALL, the main barrel", 35), ("POWERBALL, the Powerball barrel", 20), ("OZ LOTTO, the main barrel", 47)):
    s = shapes(n)
    exact = [f"{r}x{c}" for r, c in s if r * c == n]
    print(f"{name}: {n} numbers; {len(s)} shapes (rows x columns), {len(s) - 1} distinct layouts (1x{n} and {n}x1 are the same line)")
    print("  " + ", ".join(f"{r}x{c}" for r, c in s))
    print("  filled exactly, no empty cell: " + ", ".join(exact))
    print("  empty cells in the last row: " + ", ".join(f"{r}x{c}: {r * c - n}" for r, c in s if r * c != n) )
