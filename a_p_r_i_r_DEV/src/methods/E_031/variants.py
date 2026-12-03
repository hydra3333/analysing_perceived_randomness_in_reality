"""E_31: the fixed settings of each variant of Plackett-Luce Sequential Selection (the order carried forward).

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md (RAT-134),
    the family's identity, with the names the owner approved (Q3, decision log entry 628).

Which of the project's own modules it uses
    None.

What uses it
    E_031/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    class_rule: 'PREV' (a ball's exit position in the draw at the position itself) or 'LAST' (at its latest
        appearance up to and including the position).
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 for every variant (as E_22, E_45,
        E_46 and E_48, so that they share their first target); it equals the variant's "minimum_earlier_draws" in
        its VARIANT.json.
    """
    class_rule: str
    minimum_earlier_draws: int


# The two variants (specification section 4.1): the classes from the previous draw, or from each ball's latest
# appearance.
VARIANTS = MappingProxyType({
    'ORDER_PREV_V1': VariantSettings(class_rule='PREV', minimum_earlier_draws=52),
    'ORDER_LAST_V1': VariantSettings(class_rule='LAST', minimum_earlier_draws=52),
})
