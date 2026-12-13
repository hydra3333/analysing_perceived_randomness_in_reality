"""E_37: Spline and Local-Polynomial Extrapolation - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_037.core_v1 and E_037.variants. It
    holds no code. Two kinds of variant: a parametric spline of each number's recent path in the plane (recent rate,
    absence), extended one draw along its end tangent; and a penalised B-spline of each number's 0/1 history, read
    one draw past the data as its value or its slope.
Which part of the specification it carries out
    doc/Predictive_Randomness_E37_Method_Specification_v0_2.md (RAT-173), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_037.core_v1).
"""
