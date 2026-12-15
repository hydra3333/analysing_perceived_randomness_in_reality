"""E_73: Outcome-Conditioned Pilot-Wave Path-Memory Field - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    The grid each variant searches (its modes, memories and revival times) is built from these settings by
    E_073/core_v1.grid_of.
Which part of the specification it carries out
    doc/Predictive_Randomness_E73_Method_Specification_v0_2.md (RAT-177), sections 1 and 3 (step 2).
Which of the project's own modules it uses
    None.
What uses it
    E_073/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

# The two forms of the field (section 2.2): one standing mode at a time, or modes 1 to 3 together as a free wave.
STANDING = 'STANDING'
WAVE = 'WAVE'
# The two readouts (section 3, step 4): the field's real part, or its squared size less its mean over the barrel.
AMPLITUDE = 'AMPLITUDE'
INTENSITY = 'INTENSITY'


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    form: STANDING (alpha 0, one mode h of 1, 2, 3 searched) or WAVE (modes 1, 2, 3 together; no spreading or a
        revival time searched).
    readout: AMPLITUDE or INTENSITY.
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's.
    """
    form: str
    readout: str
    minimum_earlier_draws: int


# The three variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'DBB_PATH_MEMORY_STANDING_V1': VariantSettings(form=STANDING, readout=AMPLITUDE, minimum_earlier_draws=104),
    'DBB_PATH_MEMORY_WAVE_AMP_V1': VariantSettings(form=WAVE, readout=AMPLITUDE, minimum_earlier_draws=104),
    'DBB_PATH_MEMORY_WAVE_INT_V1': VariantSettings(form=WAVE, readout=INTENSITY, minimum_earlier_draws=104),
})
