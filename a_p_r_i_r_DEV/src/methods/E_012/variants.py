"""E_12: the fixed settings of each variant of Hidden Markov Propensity Regimes (the spectral form; regime-inspired).

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-132),
    the family's identity, with the names the owner approved (Q3, decision log entry 628).

Which of the project's own modules it uses
    None.

What uses it
    E_012/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    window: W, how many of the latest draws make the present evidence (and the evidence before each library
        position), 1 or 8.
    power: P, how many times the link matrix is applied, 3 for both variants.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 for every variant (as E_22, E_45,
        E_46 and E_48, so that they share their first target); it equals the variant's "minimum_earlier_draws" in
        its VARIANT.json.
    """
    window: int
    power: int
    minimum_earlier_draws: int


# The two variants (specification section 2.1): the present evidence the last draw, or the last eight draws;
# the link matrix applied three times in both.
VARIANTS = MappingProxyType({
    'REGIME_W1_P3_V1': VariantSettings(window=1, power=3, minimum_earlier_draws=52),
    'REGIME_W8_P3_V1': VariantSettings(window=8, power=3, minimum_earlier_draws=52),
})
