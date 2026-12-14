"""E_72: Gap-Sequence Spline - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_072.core_v1 and E_072.variants. It
    holds no code. Each number's completed gaps between appearances, in order, are fitted by a penalised cubic
    B-spline extended one gap to predict the gap now in progress; the score says how overdue the number is by that
    prediction. A family of its own (E_37 shortlist item 3), so that E_037 is not changed (entry 1119).
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_072.core_v1).
"""
