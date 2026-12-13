"""E_37: Spline and Local-Polynomial Extrapolation - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
Which part of the specification it carries out
    doc/Predictive_Randomness_E37_Method_Specification_v0_2.md (RAT-173), section 1 (the parametric minima 38 and
    64, the owner's choice at ratification).
Which of the project's own modules it uses
    None.
What uses it
    E_037/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    kind: 'PARAM' (the parametric spline) or 'PSPLINE' (the penalised B-spline).
    trajectory: PARAM only: how many of the latest draws make the path, 26 or 52; None for PSPLINE.
    span: PSPLINE only: how many of the latest draws are fitted, 104, or None for every earlier draw.
    reading: PSPLINE only: 'END' (the value at the target) or 'SLOPE' (the slope there); None for PARAM.
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's.
    """
    kind: str
    trajectory: int | None
    span: int | None
    reading: str | None
    minimum_earlier_draws: int


# The six variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'PARAM_SPLINE_M26_V1': VariantSettings(kind='PARAM', trajectory=26, span=None, reading=None,
        minimum_earlier_draws=38),
    'PARAM_SPLINE_M52_V1': VariantSettings(kind='PARAM', trajectory=52, span=None, reading=None,
        minimum_earlier_draws=64),
    'PSPLINE_END_W104_V1': VariantSettings(kind='PSPLINE', trajectory=None, span=104, reading='END',
        minimum_earlier_draws=104),
    'PSPLINE_SLOPE_W104_V1': VariantSettings(kind='PSPLINE', trajectory=None, span=104, reading='SLOPE',
        minimum_earlier_draws=104),
    'PSPLINE_END_FULL_V1': VariantSettings(kind='PSPLINE', trajectory=None, span=None, reading='END',
        minimum_earlier_draws=104),
    'PSPLINE_SLOPE_FULL_V1': VariantSettings(kind='PSPLINE', trajectory=None, span=None, reading='SLOPE',
        minimum_earlier_draws=104),
})
