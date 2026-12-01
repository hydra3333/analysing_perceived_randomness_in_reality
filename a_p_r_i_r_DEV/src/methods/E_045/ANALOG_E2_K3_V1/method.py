"""E_45 variant ANALOG_E2_K3_V1: the variant's own entry file.

What this file is for
    It is the one file the engine imports for this variant (research/variant_folders.load_method), and its
    compute() and verify() are what research/forecast_engine.compute_target calls for each target. It holds no
    calculation: it checks that a task is for this variant and passes it to the family's shared calculation,
    E_045/core_v1.py, which picks this variant's settings (the line ANALOG_E2_K3_V1 of E_045/variants.py): a
    situation is the last 2 earlier draws, and the 3 nearest past situations are wanted.

Which part of the specification it carries out
    doc/Predictive_Randomness_E45_Method_Specification_v0_2.md (RAT-113), section 1.

Which of the project's own modules it uses
    E_045.core_v1    compute() and verify() of the family

What uses it
    research/variant_folders.load_method imports it; research/forecast_engine.compute_target calls compute() and
    then verify() for each target the research job forecasts.
"""
from E_045 import core_v1

# The variant this folder is: it equals the folder's name and the "variant" of the VARIANT.json beside it.
VARIANT_ID = 'ANALOG_E2_K3_V1'


def require_this_variant(task) -> None:
    """Refuse a task that is not for this folder's variant.

    task: the frozen MethodTask the engine built; its variant_id says which variant is wanted, for example
        'ANALOG_E2_K3_V1'.
    Returns nothing.
    Refuses (ValueError), naming both variants, a task for another variant: the folder, its VARIANT.json and
    VARIANT_ID disagree.
    """
    if task.variant_id != VARIANT_ID:
        raise ValueError(f'this is the method file of E_45 variant {VARIANT_ID}; the task is for variant '
                         f'{task.variant_id!r}. Make VARIANT_ID, the folder name and VARIANT.json agree.')


def compute(task, view):
    """Compute this variant's scores for one target from the earlier draws only.

    task: the frozen MethodTask.  view: the permitted view (the draws before the target, and nothing else).
    Returns the family core's MethodOutput unchanged (see E_045/core_v1.compute), for example
        MethodOutput(barrels={'MAIN': BarrelOutput(ranking=ScoredRanking({1: 0, 2: 0, ...})), ...}),
    or MethodOutput(barrels={}) when there are too few earlier draws.
    Refuses (ValueError) a task for another variant.
    """
    require_this_variant(task)
    return core_v1.compute(task, view)


def verify(task, view, forecast, diagnostic) -> None:
    """Check the record the engine assembled by the family core's second route.

    task, view: as for compute().  forecast: the assembled record (a dict, see E_045/core_v1.verify).
    diagnostic: always None in this system.
    Returns None when the record is right; raises ValueError (from the core) when it is not.
    """
    require_this_variant(task)
    core_v1.verify(task, view, forecast, diagnostic)
