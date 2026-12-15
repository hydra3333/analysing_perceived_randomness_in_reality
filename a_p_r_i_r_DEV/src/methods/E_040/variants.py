"""E_40: Nonlinear Phase and Periodicity Maps, as pulse-coupled clocks - the fixed settings of each variant.

What this file is for
    One table, VARIANTS, one frozen line a variant. Nothing is computed here; a different setting is a new variant.
    The grid each variant searches (its tugs, each with the three periods) is built from these settings by
    E_040/core_v1.grid_of.
Which part of the specification it carries out
    doc/Predictive_Randomness_E40_Method_Specification_v0_2.md (RAT-178), sections 1 and 3 (step 1).
Which of the project's own modules it uses
    None.
What uses it
    E_040/core_v1.py, which looks a variant's line up by the task's variant ID.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

# The tugs a coupled variant searches (section 3, step 1), in the grid's order: attraction only (RAT-178; repulsion
# is kept for later, R-042). The own clock has the one tug 0.
COUPLED_TUGS = ((1, 8), (1, 4), (1, 2))
NO_TUG = ((0, 1),)

# The resets (section 2.1): the share (rn, rd) of a drawn clock's distance from 0 taken away.
HALF_RESET = (1, 2)
IDENTICAL_RESET = (1, 1)


@dataclass(frozen=True)
class VariantSettings:
    """The fixed settings of one variant.

    tugs: the tugs (a, b) searched, in the grid's order, for example ((1, 8), (1, 4), (1, 2)).
    reset: (rn, rd), HALF_RESET or IDENTICAL_RESET.
    minimum_earlier_draws: the fewest earlier draws the variant answers for; it equals its VARIANT.json's.
    """
    tugs: tuple
    reset: tuple
    minimum_earlier_draws: int


# The three variants (specification section 1), fixed before any run on real draws.
VARIANTS = MappingProxyType({
    'PCO_OWN_CLOCK_V1': VariantSettings(tugs=NO_TUG, reset=HALF_RESET, minimum_earlier_draws=104),
    'PCO_COUPLED_IDENTICAL_RESET_V1': VariantSettings(tugs=COUPLED_TUGS, reset=IDENTICAL_RESET,
                                                      minimum_earlier_draws=104),
    'PCO_COUPLED_HALF_RESET_V1': VariantSettings(tugs=COUPLED_TUGS, reset=HALF_RESET, minimum_earlier_draws=104),
})
