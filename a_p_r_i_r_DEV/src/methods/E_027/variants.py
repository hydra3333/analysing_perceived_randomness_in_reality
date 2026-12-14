"""E_27: Nearest Neighbour of Historical Draw Sets - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E27_Method_Specification_v0_3.md (RAT-176), section 1.
Which of the project's own modules it uses
    None.
What uses it
    E_027/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    neighbours: K, the least number of neighbours (every boundary tie is kept), 3 or 12.
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's.
    """
    neighbours: int
    minimum_earlier_draws: int


# The two variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'NN_OVERLAP_K3_V1': VariantSettings(neighbours=3, minimum_earlier_draws=52),
    'NN_OVERLAP_K12_V1': VariantSettings(neighbours=12, minimum_earlier_draws=52),
})
