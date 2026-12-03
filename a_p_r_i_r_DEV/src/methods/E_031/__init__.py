"""E_31: Plackett-Luce Sequential Selection (the order carried forward) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_031.core_v1 and
    E_031.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    ORDER_PREV_V1 and ORDER_LAST_V1.
    The calculation they share is core_v1.py; their fixed settings are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-134),
    the family's identity (section 4.1) and section 7 (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_031.core_v1).
"""
