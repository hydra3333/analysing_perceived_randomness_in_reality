"""E_33: Fourier and Harmonic Occurrence Forecasts - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_033.core_v1 and E_033.variants. It
    holds no code. Each number has its own rhythm, chosen from E_58's fixed frequency grid by the least-squares fit
    of its 0/1 history that explains most; the score is the fitted wave at the target without the constant. The
    variants HARMONIC_OWN_FULL_V1, HARMONIC_OWN_W104_V1 and HARMONIC_OWN_W52_V1 differ only in the span fitted.
Which part of the specification it carries out
    doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md (RAT-172), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_033.core_v1).
"""
