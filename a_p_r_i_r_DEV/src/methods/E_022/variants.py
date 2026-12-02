"""E_22: the fixed settings of each variant of the Lagged Event-Trigger Matrices.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E22_Method_Specification_v0_2.md (RAT-121), section 1 (the variants), with the
    names the owner gave (decision log entry 590).

Which of the project's own modules it uses
    None.

What uses it
    E_022/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    lags: the highest lag L; lags 1 .. L are used, for example 1 (the primary variant) or 4.
    prior: the prior strength c, in trigger occasions (not a length of time), 52 for both variants.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 for both variants (as E_45, so that
        they share their targets); it equals the variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    lags: int
    prior: int
    minimum_earlier_draws: int


# The two variants (specification section 1): one draw back (primary, declared in advance), one to four draws back.
VARIANTS = MappingProxyType({
    'TRIGGER_LAG1_C52_V1': VariantSettings(lags=1, prior=52, minimum_earlier_draws=52),
    'TRIGGER_LAGS4_C52_V1': VariantSettings(lags=4, prior=52, minimum_earlier_draws=52),
})
