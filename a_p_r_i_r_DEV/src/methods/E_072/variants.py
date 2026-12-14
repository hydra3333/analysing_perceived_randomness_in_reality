"""E_72: Gap-Sequence Spline - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175), section 1.
Which of the project's own modules it uses
    None.
What uses it
    E_072/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    latest_gaps: how many of the latest completed gaps are fitted, 26, or None for every completed gap (counted in
        gaps, after the gaps and the absence have been found from the full history).
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's.
    """
    latest_gaps: int | None
    minimum_earlier_draws: int


# The two variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'GAP_SPLINE_FULL_V1': VariantSettings(latest_gaps=None, minimum_earlier_draws=52),
    'GAP_SPLINE_LAST26_V1': VariantSettings(latest_gaps=26, minimum_earlier_draws=52),
})
