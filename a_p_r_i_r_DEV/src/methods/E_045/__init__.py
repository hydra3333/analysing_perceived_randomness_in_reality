"""E_45: Delay-Embedded Nearest-Analogue Forecast (the project owner's Method B) - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_045.core_v1 and
    E_045.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    ANALOG_E2_K3_V1 and ANALOG_E3_K4_V1. The calculation they share is core_v1.py and their fixed settings are in
    variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E45_Method_Specification_v0_2.md (RAT-113), section 11 (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_045.core_v1).
"""
