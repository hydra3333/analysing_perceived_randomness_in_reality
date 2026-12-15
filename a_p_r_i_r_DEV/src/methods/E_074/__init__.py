"""E_74: Avalanche Susceptibility, a sandpile on the ring of labels - the family's package file.

What this file is for
    It makes the family folder a Python package, so that its files import as E_074.core_v1 and E_074.variants. It
    holds no code. A barrel's numbers sit round a ring; each drawn number drops a grain on its place; a place of three
    or more topples (one grain to each neighbour, one lost); a number's probe is the number of topplings one more
    grain there would cause, and its score is that probe, centred, times one strength learned from earlier draws.
Which part of the specification it carries out
    doc/Predictive_Randomness_E74_Method_Specification_v0_2.md (RAT-180), sections 1 and 9.
Which of the project's own modules it uses
    None.
What uses it
    Python, whenever a file of this family is imported (the variant's method.py imports E_074.core_v1).
"""
