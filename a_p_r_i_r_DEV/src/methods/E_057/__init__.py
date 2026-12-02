"""E_57: Fixed-Size Determinantal Seven-Set Model - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_057.core_v1 and
    E_057.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    DPP_BALANCE_DYNAMIC_V1 and DPP_RIVALS_STATIC_V1. The calculation they share is core_v1.py; their fixed settings
    are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E57_Method_Specification_v0_2.md (RAT-124), section 1 (identity) and section 11
    (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_057.core_v1).
"""
