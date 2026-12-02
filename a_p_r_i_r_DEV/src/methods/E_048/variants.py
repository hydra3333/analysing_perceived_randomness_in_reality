"""E_48: the fixed settings of each variant of the Cross-Mapping of Potentially Connected Processes.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md (RAT-131), section 3.1 (the variants), with the
    names the owner approved (decision log entry 617).

Which of the project's own modules it uses
    None.

What uses it
    E_048/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    pattern_draws: E, how many of the latest draws a number's own pattern spans, 2 or 3.
    prior: the prior strength c, in pretend occasions at the base rate, 52 for both variants (as E_22).
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 for both variants (as E_45 and E_22,
        so that they share their first target); it equals the variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    pattern_draws: int
    prior: int
    minimum_earlier_draws: int


# The two variants (specification section 3.1): patterns of the last two draws and of the last three; the
# contrast of the family is the depth of the pattern.
VARIANTS = MappingProxyType({
    'XMAP_E2_C52_V1': VariantSettings(pattern_draws=2, prior=52, minimum_earlier_draws=52),
    'XMAP_E3_C52_V1': VariantSettings(pattern_draws=3, prior=52, minimum_earlier_draws=52),
})
