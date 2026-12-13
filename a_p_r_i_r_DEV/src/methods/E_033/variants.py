"""E_33: Fourier and Harmonic Occurrence Forecasts - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md (RAT-172), section 1 (W52 needing 52 earlier
    draws, the owner's choice at ratification).
Which of the project's own modules it uses
    None.
What uses it
    E_033/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    span: how many of the latest earlier draws are fitted, for example 104; None for every earlier draw.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, for example 104; it equals the
        variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    span: int | None
    minimum_earlier_draws: int


# The three variants (specification section 1): the whole history, the latest 104 and the latest 52 draws (the
# spans of E_58 and E_59), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'HARMONIC_OWN_FULL_V1': VariantSettings(span=None, minimum_earlier_draws=104),
    'HARMONIC_OWN_W104_V1': VariantSettings(span=104, minimum_earlier_draws=104),
    'HARMONIC_OWN_W52_V1': VariantSettings(span=52, minimum_earlier_draws=52),
})
