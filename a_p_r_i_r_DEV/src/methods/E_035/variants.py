"""E_35: Singular Spectrum Analysis - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175), section 1.
Which of the project's own modules it uses
    None.
What uses it
    E_035/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    embedding: L, the trajectory matrix's rows (the window length), 52 or 26.
    components: r, how many leading components are kept, 3.
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's. Every
        earlier draw is used.
    """
    embedding: int
    components: int
    minimum_earlier_draws: int


# The two variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'SSA_L52_R3_FULL_V1': VariantSettings(embedding=52, components=3, minimum_earlier_draws=104),
    'SSA_L26_R3_FULL_V1': VariantSettings(embedding=26, components=3, minimum_earlier_draws=104),
})
