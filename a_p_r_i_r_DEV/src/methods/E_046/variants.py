"""E_46: the fixed settings of each variant of the Local S-Map Nonlinear State Forecast.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md (RAT-130), section 2.1 (the variants), with the
    names the owner approved (decision log entry 617).

Which of the project's own modules it uses
    None.

What uses it
    E_046/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    situation_draws: E, how many of the latest earlier draws make a situation, 2 for both variants.
    weight_base: (numerator, denominator): a library position's weight is (numerator / denominator) ^ likeness,
        (1, 1) for equal weights (GLOBAL) or (3, 2) (LOCAL).
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 for both variants (as E_45 and E_22,
        so that they share their first target); it equals the variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    situation_draws: int
    weight_base: tuple
    minimum_earlier_draws: int


# The two variants (specification section 2.1): the all-library equal-weight fit and the localised fit, both with
# situations of the last two draws; the contrast of the family is the weighting.
VARIANTS = MappingProxyType({
    'SMAP_E2_GLOBAL_V1': VariantSettings(situation_draws=2, weight_base=(1, 1), minimum_earlier_draws=52),
    'SMAP_E2_LOCAL_V1': VariantSettings(situation_draws=2, weight_base=(3, 2), minimum_earlier_draws=52),
})
