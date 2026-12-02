"""E_22: Lagged Event-Trigger Matrices - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_022.core_v1 and
    E_022.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    TRIGGER_LAG1_C52_V1 and TRIGGER_LAGS4_C52_V1. The calculation they share is core_v1.py; their fixed settings
    are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E22_Method_Specification_v0_2.md (RAT-121), section 1 (identity) and section 11
    (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_022.core_v1).
"""
