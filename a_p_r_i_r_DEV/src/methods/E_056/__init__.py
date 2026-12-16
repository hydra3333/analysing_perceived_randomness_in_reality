"""E_56: The Fortunes of Simple Predictors (follow or fade) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_056.core_v1 and E_056.variants. It
    holds no code. Three rules of thumb (back the last draw's numbers; back the most frequent of the 12 draws
    before; back the most frequent of all earlier draws) each keep a running tally of their luck, their fortune;
    the family leans on each in proportion to its fortune, and one strength of either sign decides whether to
    follow the fortunes or fade them. Four variants: memories of 1 draw, 13 draws and everything (the non-fading
    comparator), and the direct first-order control (each rule weighted by its mean earlier success).
Which part of the specification it carries out
    doc/Predictive_Randomness_E56_Method_Specification_v0_4.md (RAT-182), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_056.core_v1).
"""
