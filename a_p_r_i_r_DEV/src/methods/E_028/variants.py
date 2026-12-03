"""E_28: the fixed settings of each variant of Markov Transitions of Draw Summaries.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-133),
    the family's identity, with the names the owner approved (Q3, decision log entry 628).

Which of the project's own modules it uses
    None.

What uses it
    E_028/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    summary: the summary of a draw, 'SUM', 'EDGE' or 'ODD' (each number's weight: itself; twice its distance
        from the middle of the range; 1 if odd).
    bands: how many bands of the summary, 3 for every variant.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 for every variant (as E_22, E_45,
        E_46 and E_48, so that they share their first target); it equals the variant's "minimum_earlier_draws" in
        its VARIANT.json.
    """
    summary: str
    bands: int
    minimum_earlier_draws: int


# The three variants (specification section 3.1): the level, the edge and the parity of a draw, three bands each.
VARIANTS = MappingProxyType({
    'SUMMARY_SUM_B3_V1': VariantSettings(summary='SUM', bands=3, minimum_earlier_draws=52),
    'SUMMARY_EDGE_B3_V1': VariantSettings(summary='EDGE', bands=3, minimum_earlier_draws=52),
    'SUMMARY_ODD_B3_V1': VariantSettings(summary='ODD', bands=3, minimum_earlier_draws=52),
})
