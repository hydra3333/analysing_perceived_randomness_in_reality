"""E_11: Change-Point Segmented Propensities - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md (RAT-172), section 1.
Which of the project's own modules it uses
    None.
What uses it
    E_011/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    hazard: the chance that a new segment begins before a draw, for example 1/52 (an expected segment of 52 draws).
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52; it equals the variant's
        "minimum_earlier_draws" in its VARIANT.json.
    """
    hazard: float
    minimum_earlier_draws: int


# The two variants (specification section 1): expected segments of 52 and 208 draws, matching E_9's and E_17's
# memories; fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'BOCPD_H52_V1': VariantSettings(hazard=1.0 / 52.0, minimum_earlier_draws=52),
    'BOCPD_H208_V1': VariantSettings(hazard=1.0 / 208.0, minimum_earlier_draws=52),
})
