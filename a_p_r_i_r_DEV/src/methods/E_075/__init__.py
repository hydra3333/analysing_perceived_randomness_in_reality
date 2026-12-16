"""E_75: Time's Arrow, the circulation of appearances between consecutive draws - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_075.core_v1 and E_075.variants. It
    holds no code. For every pair of numbers the family counts, over all earlier pairs of consecutive draws, "i, then
    j" less "j, then i"; takes out the part explained by levels alone; and, before each draw, follows the remaining
    circulation out of the numbers just drawn. Three variants: the whole circulation with the hand-on into the last
    draw left out; its dominant vortex (the strongest plane only); and the whole circulation with that hand-on in.
Which part of the specification it carries out
    doc/Predictive_Randomness_E75_Method_Specification_v0_5.md (RAT-181), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_075.core_v1).
"""
