"""E_30: Draw-Order Transition Signatures (the cross-number exit link) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_030.core_v1 and
    E_030.variants. It holds no code. The family's one variant has its own folder here (method.py and
    VARIANT.json): EXIT_LINK_V1. The calculation is core_v1.py; the variant's fixed settings are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md (RAT-191),
    the family's identity (sections 2.2 and 8, D2(i)).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports the variant's
    method.py, which imports E_030.core_v1).
"""
