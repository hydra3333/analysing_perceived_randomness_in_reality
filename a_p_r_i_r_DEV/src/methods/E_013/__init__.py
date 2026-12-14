"""E_13: Latent State-Space Drift - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_013.core_v1 and E_013.variants. It
    holds no code. Each number's 0/1 history is treated as a noisy observation of a level that drifts with a slowly
    changing slope (a local linear trend); the score is the one-step prediction of the level.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_013.core_v1).
"""
