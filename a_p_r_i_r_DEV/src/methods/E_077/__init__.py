"""E_77: Mobius Memory (does a number keep a rhythm in which events act on one another?) - the family's package.

What this file is for
    It makes the family folder a Python package, so that its files import as E_077.core_v1 and E_077.variants. It
    holds no code. Every number carries a point in a disk, turned each draw by one rotation (one turn for every
    average wait of a number) and moved one way if drawn and the other way if not; where it stands depends on the
    order of the number's appearances. Two strengths, fitted to the earlier draws, turn the points into scores.
    Four variants: Mobius moves at memory scales 26 and 52, the fading linear control at 52, and what Mobius 52
    holds beyond the control.
Which part of the specification it carries out
    doc/Predictive_Randomness_E77_Method_Specification_v0_3.md (RAT-185), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (each variant's method.py imports E_077.core_v1).
"""
