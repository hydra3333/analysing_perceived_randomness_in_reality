"""E_77: Mobius Memory (does a number keep a rhythm in which events act on one another?) - each variant's settings.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    Two settings differ between the four variants: the kind of memory (the Mobius moves, the fading linear control,
    or Mobius 52 beyond the control) and its memory scale m (26 or 52 draws).
Which part of the specification it carries out
    doc/Predictive_Randomness_E77_Method_Specification_v0_3.md (RAT-185), sections 0A (differences 1, 2 and 8) and
    1.
Which of the project's own modules it uses
    None.
What uses it
    E_077/core_v1.py, which looks a variant's line up by the task's variant ID and reads the three kinds.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

# The kinds of memory (section 1).
MOBIUS = 'MOBIUS'            # the disk's own move, z <- (w + a) / (1 + a w)
LINEAR = 'LINEAR'            # the control: the fading linear step, l <- rho w + d
BEYOND = 'BEYOND'            # Mobius readouts less the part a straight-line fit on the control's gives (2.6)


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    kind: MOBIUS, LINEAR or BEYOND.
    scale: m, the nominal memory scale in draws, for example 26 or 52 (for BEYOND, both memories' scale).
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's, 104.
    """
    kind: str
    scale: int
    minimum_earlier_draws: int


# The four variants (specification section 1), fixed before any run on real draws (RAT-183, RAT-185).
VARIANTS = MappingProxyType({
    'MOBIUS_MEMORY26_V1': VariantSettings(kind=MOBIUS, scale=26, minimum_earlier_draws=104),
    'MOBIUS_MEMORY52_V1': VariantSettings(kind=MOBIUS, scale=52, minimum_earlier_draws=104),
    'LINEAR_MEMORY52_V1': VariantSettings(kind=LINEAR, scale=52, minimum_earlier_draws=104),
    'MOBIUS_BEYOND_LINEAR52_V1': VariantSettings(kind=BEYOND, scale=52, minimum_earlier_draws=104),
})
