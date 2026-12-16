"""E_76: Reflection Memory (does the order of the draws leave a direction?) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_076.core_v1 and E_076.variants. It
    holds no code. Each earlier draw is a mirror (a reflection) in the space of the numbers; the mirrors applied in
    the order the draws came, less the same mirrors applied in the opposite order, read against the last earlier
    draw, give a field over the numbers; one strength of either sign, fitted to the earlier draws, turns it into
    scores. Reversing the older draws turns the field upside down. Three variants: the product of the last 2 older
    draws, of the last 8, and of every older draw. Both routes are exact.
Which part of the specification it carries out
    doc/Predictive_Randomness_E76_Method_Specification_v0_3.md (RAT-184), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_076.core_v1).
"""
