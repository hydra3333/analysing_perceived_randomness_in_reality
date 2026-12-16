"""E_76: Reflection Memory (does the order of the draws leave a direction?) - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    One setting differs between the three variants: the length of the product of reflections (the last 2 older
    draws, the last 8, or every older draw).
Which part of the specification it carries out
    doc/Predictive_Randomness_E76_Method_Specification_v0_3.md (RAT-184), sections 0A (differences 1 and 2) and 1.
Which of the project's own modules it uses
    None.
What uses it
    E_076/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's, for
        example 104.
    length: how many older draws the product holds, for example 2 or 8; None for every older draw.
    """
    minimum_earlier_draws: int
    length: int | None


# The three variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'REFLECT_LAST2_V1': VariantSettings(minimum_earlier_draws=104, length=2),
    'REFLECT_LAST8_V1': VariantSettings(minimum_earlier_draws=104, length=8),
    'REFLECT_WHOLE_V1': VariantSettings(minimum_earlier_draws=104, length=None),
})
