"""E_29: the fixed settings of the variant of Physical Draw Position Preferences (the first-out contrast).

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in the
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md (RAT-191),
    the family's identity, with the name the owner ratified (D2(i), decision log entry 1333).

Which of the project's own modules it uses
    None.

What uses it
    E_029/core_v1.py, which looks the variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 (as E_22, E_31 and E_30, so that
        they share their first target); it equals the variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    minimum_earlier_draws: int


# The one variant (specification section 2.1): each ball's accumulated first-out excess over the whole history.
VARIANTS = MappingProxyType({
    'FIRST_OUT_V1': VariantSettings(minimum_earlier_draws=52),
})
