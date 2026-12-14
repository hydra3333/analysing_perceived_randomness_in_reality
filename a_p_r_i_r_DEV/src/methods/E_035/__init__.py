"""E_35: Singular Spectrum Analysis - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_035.core_v1 and E_035.variants. It
    holds no code. Each number's 0/1 history over every earlier draw is embedded in a trajectory matrix, reduced to
    its three leading components, smoothed back into a series and continued one draw by the recurrent forecast.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_035.core_v1).
"""
