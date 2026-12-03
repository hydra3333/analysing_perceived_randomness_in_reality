"""E_12: Hidden Markov Propensity Regimes (the spectral form; regime-inspired) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_012.core_v1 and
    E_012.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    REGIME_W1_P3_V1 and REGIME_W8_P3_V1.
    The calculation they share is core_v1.py; their fixed settings are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-132),
    the family's identity (section 2.1) and section 7 (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_012.core_v1).
"""
