"""E_40: Nonlinear Phase and Periodicity Maps, as pulse-coupled clocks - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_040.core_v1 and E_040.variants. It
    holds no code. Every number carries a clock on an exact whole-number dial; drawn numbers' clocks are reset part
    of the way to the top and tug the other clocks toward their own phases; the dial is read at the next draw
    (pulse-coupled oscillators inspired).
Which part of the specification it carries out
    doc/Predictive_Randomness_E40_Method_Specification_v0_2.md (RAT-178), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_040.core_v1).
"""
