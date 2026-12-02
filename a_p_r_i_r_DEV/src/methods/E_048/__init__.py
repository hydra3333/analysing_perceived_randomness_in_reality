"""E_48: Cross-Mapping of Potentially Connected Processes (the internal form) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_048.core_v1 and
    E_048.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    XMAP_E2_C52_V1 and XMAP_E3_C52_V1. The calculation they share is core_v1.py; their fixed settings are in
    variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md (RAT-131), sections 3.1 (identity) and 7
    (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_048.core_v1).
"""
