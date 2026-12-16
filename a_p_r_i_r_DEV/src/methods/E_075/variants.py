"""E_75: Time's Arrow, the circulation of appearances between consecutive draws - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    Two settings differ between the three variants: which flow is followed (the whole circulation, or its dominant
    vortex) and whether the hand-on into the probe draw is counted in the table. The vortex's guards (SEPARATION,
    SNAP) are the idea's own constants, held in E_075/core_v1.py.
Which part of the specification it carries out
    doc/Predictive_Randomness_E75_Method_Specification_v0_5.md (RAT-181), sections 0A (differences 1 to 3) and 1.
Which of the project's own modules it uses
    None.
What uses it
    E_075/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

# The two flows a variant can follow (specification sections 2.2 and 2.4).
CIRCULATION = 'CIRCULATION'
VORTEX = 'VORTEX'


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's, for
        example 104.
    flow: CIRCULATION (every current counted) or VORTEX (the strongest plane only).
    latest_hand_on: True if the hand-on into the probe draw is counted in the table before the flow is taken
        (ARROW_CIRCULATION_LATEST_V1); False if it is left out.
    """
    minimum_earlier_draws: int
    flow: str
    latest_hand_on: bool


# The three variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'ARROW_CIRCULATION_V1': VariantSettings(minimum_earlier_draws=104, flow=CIRCULATION, latest_hand_on=False),
    'ARROW_VORTEX_V1': VariantSettings(minimum_earlier_draws=104, flow=VORTEX, latest_hand_on=False),
    'ARROW_CIRCULATION_LATEST_V1': VariantSettings(minimum_earlier_draws=104, flow=CIRCULATION, latest_hand_on=True),
})
