"""E_57: the fixed settings of each variant of the Fixed-Size Determinantal Seven-Set Model.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E57_Method_Specification_v0_2.md (RAT-124), section 1 (the variants), with the
    names settled by the two AIs' consensus at the owner's direction (decision log entries 599 and 600).

Which of the project's own modules it uses
    None.

What uses it
    E_057/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    readout: 'DYNAMIC' (each number's exact chance under the law tilted against the latest draw's lean) or 'STATIC'
        (each number's place on the attribute).
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 104 for both variants (as E_58, E_59 and
        E_61, so that they share their targets); it equals the variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    readout: str
    minimum_earlier_draws: int


# The two variants (specification section 1): the dynamic law (primary, declared in advance) and the static rivals.
VARIANTS = MappingProxyType({
    'DPP_BALANCE_DYNAMIC_V1': VariantSettings(readout='DYNAMIC', minimum_earlier_draws=104),
    'DPP_RIVALS_STATIC_V1': VariantSettings(readout='STATIC', minimum_earlier_draws=104),
})
