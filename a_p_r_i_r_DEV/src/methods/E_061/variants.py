"""E_61: the fixed settings of each variant of the Guided-Particle Circulation on the ring of the numbers.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E61_Method_Specification_v0_2.md (RAT-123), section 1 (the variants), with the
    names and the title the owner gave (decision log entry 590).

Which of the project's own modules it uses
    None.

What uses it
    E_061/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    crests: the greatest number of crests H round the ring; h = 1 .. H are searched, for example 1 (the primary
        variant) or 3.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 104 for both variants (as E_58 and
        E_59, so that the five share their targets); it equals the variant's "minimum_earlier_draws" in its
        VARIANT.json.
    """
    crests: int
    minimum_earlier_draws: int


# The two variants (specification section 1): one crest (primary, declared in advance), the best of one to three.
VARIANTS = MappingProxyType({
    'DBB_LABEL_RING_K1_V1': VariantSettings(crests=1, minimum_earlier_draws=104),
    'DBB_LABEL_RING_K3_V1': VariantSettings(crests=3, minimum_earlier_draws=104),
})
