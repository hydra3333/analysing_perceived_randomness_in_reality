"""E_61: Guided-Particle Circulation on the ring of the numbers - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_061.core_v1 and
    E_061.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    DBB_LABEL_RING_K1_V1 and DBB_LABEL_RING_K3_V1. The calculation they share is core_v1.py, which uses
    the frozen table and the band of the shared helper _shared/wave_fit_v1.py (also used by E_058 and E_059); their
    fixed settings are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E61_Method_Specification_v0_2.md (RAT-123), section 1 (identity) and section 11
    (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_061.core_v1).
"""
