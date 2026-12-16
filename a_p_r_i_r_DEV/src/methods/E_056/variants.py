"""E_56: The Fortunes of Simple Predictors (follow or fade) - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    Two settings differ between the four variants: the form (the fortunes with one fitted strength, or the direct
    first-order control) and, for the fortunes, the memory lambda. The three rules and the span of 12 are the
    idea's own constants, held in E_056/core_v1.py.
Which part of the specification it carries out
    doc/Predictive_Randomness_E56_Method_Specification_v0_4.md (RAT-182), sections 0A (differences 1, 3 and 4) and 1.
Which of the project's own modules it uses
    None.
What uses it
    E_056/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

# The two forms (specification sections 2.3 and 2.4).
FORTUNES = 'FORTUNES'
DIRECT = 'DIRECT'


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's, for
        example 104.
    form: FORTUNES (fortunes and one shared strength) or DIRECT (each rule by its mean earlier success).
    memory: lambda for the fortunes, for example 12 / 13; unused (0.0) for DIRECT.
    """
    minimum_earlier_draws: int
    form: str
    memory: float


# The four variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'FORTUNES_MEMORY1_V1': VariantSettings(minimum_earlier_draws=104, form=FORTUNES, memory=0.0),
    'FORTUNES_MEMORY13_V1': VariantSettings(minimum_earlier_draws=104, form=FORTUNES, memory=12 / 13),
    'FORTUNES_FULL_MEMORY_V1': VariantSettings(minimum_earlier_draws=104, form=FORTUNES, memory=1.0),
    'FORTUNES_DIRECT_V1': VariantSettings(minimum_earlier_draws=104, form=DIRECT, memory=0.0),
})
