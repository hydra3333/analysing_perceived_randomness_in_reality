"""E_13: Latent State-Space Drift - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md (RAT-175), section 1.
Which of the project's own modules it uses
    None.
What uses it
    E_013/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    memory: M, the variance-ratio label: the level's variance ratio is (1/M)^2 and the slope's (1/M)^4. It is not a
        window: every earlier draw is used.
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's.
    """
    memory: int
    minimum_earlier_draws: int


# The two variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'LLT_MEMORY52_V1': VariantSettings(memory=52, minimum_earlier_draws=52),
    'LLT_MEMORY208_V1': VariantSettings(memory=208, minimum_earlier_draws=52),
})
