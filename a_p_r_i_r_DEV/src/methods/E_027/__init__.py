"""E_27: Nearest Neighbour of Historical Draw Sets - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_027.core_v1 and E_027.variants. It
    holds no code. The earlier draws most like the latest draw, as whole sets, and what followed them, against what
    followed draws in general.
Which part of the specification it carries out
    doc/Predictive_Randomness_E27_Method_Specification_v0_3.md (RAT-176), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_027.core_v1).
"""
