"""E_45: the fixed settings of each variant of the Delay-Embedded Nearest-Analogue Forecast.

What this file is for
    One table, VARIANTS, with one line for each variant of the family: the settings that variant always uses.
    Nothing is computed here. A variant's settings never change: a different setting is a new variant with a new
    name (and a new folder, VARIANT.json and line here). minimum_earlier_draws equals the same number in each
    variant's VARIANT.json.

Which part of the specification it carries out
    doc/Predictive_Randomness_E45_Method_Specification_v0_2.md (RAT-113), section 1 (the variants) and its
    question Q4 to Q6 as the owner answered them (decision log entry 565).

Which of the project's own modules it uses
    None.

What uses it
    E_045/core_v1.py, which looks a variant's line up by the task's variant ID.
"""
from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    situation_draws: E, how many of the latest earlier draws make a situation, for example 2.
    nearest_wanted: k, the fewest nearest past situations wanted (E + 1, simplex projection's count); every
        position tying at the k-th largest likeness is included too, for example 3.
    minimum_earlier_draws: the fewest earlier draws the variant answers for, 52 (the owner's Method B burn-in);
        it equals the variant's "minimum_earlier_draws" in its VARIANT.json.
    """
    situation_draws: int
    nearest_wanted: int
    minimum_earlier_draws: int


# The two variants (specification section 1): the primary one, declared in advance, with situations of the last
# two draws and the three nearest wanted; and the secondary one with three draws and four.
VARIANTS = MappingProxyType({
    'ANALOG_E2_K3_V1': VariantSettings(situation_draws=2, nearest_wanted=3, minimum_earlier_draws=52),
    'ANALOG_E3_K4_V1': VariantSettings(situation_draws=3, nearest_wanted=4, minimum_earlier_draws=52),
})
