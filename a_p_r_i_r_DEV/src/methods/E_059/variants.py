"""E_59: the fixed settings of each variant of the Draw-Conditioned Coupled Latent-Wave Field.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md (RAT-117), section 1 (the variants)
    and questions 4 to 6 as the owner answered them (decision log entry 579).

Which of the project's own modules it uses
    None.

What uses it
    E_059/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    span: how many of the latest earlier draws each number's timing is fitted from, for example 104; None for all
        of them (E_58). The rhythm itself is always chosen from all the earlier draws.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 104 for every variant of E_58 and
        E_59, so that all three are scored on the same targets; it equals the variant's "minimum_earlier_draws" in
        its VARIANT.json.
    """
    span: int | None
    minimum_earlier_draws: int


# The variants (specification section 1): the primary one, declared in advance, fitted from the latest 104
# draws; and the secondary one, fitted from the latest 52.
VARIANTS = MappingProxyType({
    'DBB_PILOT_WAVE_W104_V1': VariantSettings(span=104, minimum_earlier_draws=104),
    'DBB_PILOT_WAVE_W52_V1': VariantSettings(span=52, minimum_earlier_draws=104),
})
