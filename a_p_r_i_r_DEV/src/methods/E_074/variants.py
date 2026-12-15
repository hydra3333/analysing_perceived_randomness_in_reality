"""E_74: Avalanche Susceptibility, a sandpile on the ring of labels - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    The family has one variant and the one setting that differs between variants is the minimum history: the ring,
    the threshold of three and the one grain lost a toppling are the idea itself, held as constants in
    E_074/core_v1.py.
Which part of the specification it carries out
    doc/Predictive_Randomness_E74_Method_Specification_v0_2.md (RAT-180), sections 0A (differences 1 and 2) and 1.
Which of the project's own modules it uses
    None.
What uses it
    E_074/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's, for
        example 104.
    """
    minimum_earlier_draws: int


# The one variant (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'AVALANCHE_PROBE_V1': VariantSettings(minimum_earlier_draws=104),
})
