"""E_58: Unconditioned Coupled Latent-Wave Field - the family's package file.

What this file is for
    It makes the family folder a Python package, so that the family's files import as E_058.core_v1 and
    E_058.variants. It holds no code. Each variant has its own folder here (method.py and VARIANT.json):
    DBB_PILOT_WAVE_ALL_V1. The calculation they share is core_v1.py, which uses the shared helper
    _shared/wave_fit_v1.py (also used by E_059); their fixed settings are in variants.py.

Which part of the specification it carries out
    doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md (RAT-117), section 1 (identity) and
    section 11 (the files).

Which of the project's own modules it uses
    None.

What uses it
    Python, whenever a file of this family is imported (research/variant_folders.load_method imports a variant's
    method.py, which imports E_058.core_v1).
"""
