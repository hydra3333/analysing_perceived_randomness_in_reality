"""E_11: Change-Point Segmented Propensities - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_011.core_v1 and E_011.variants. It
    holds no code. Each number's chance is taken to be constant within segments that begin afresh at unannounced
    draws; the score is the exact posterior predictive chance at the target (Bayesian online change-point
    detection, every run length kept). The variants BOCPD_H52_V1 and BOCPD_H208_V1 differ only in the hazard.
Which part of the specification it carries out
    doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md (RAT-172), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_011.core_v1).
"""
