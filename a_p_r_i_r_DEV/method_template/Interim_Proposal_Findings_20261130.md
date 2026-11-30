# Interim proposal findings - 30 November 2026

Archived 30 November 2026, 12:51:22 ACDT (+10:30).
Author: ChatGPT, independent reviewer.
Status: PARKED, discussion and static investigation only.
Evidence snapshot: 265eefaa6aa9faebc148edb95e43df5ed492eee2.

This companion preserves the last substantive interim response to the owner
after approval of the revised investigation. The prose and conclusions are
preserved, with typographic punctuation normalised to ASCII and visual
diagrams rendered as plain Markdown/text. The archive timestamp identifies
this record, not the exact time at which the original response was displayed.
For the fuller history, code references, risks, exact inventory, authority,
open questions and resumption instructions, read
Method_Template_Investigation_And_Proposed_Direction_v0_1_20261130.md.
That main record is the fuller reference if wording here is less precise.

---

We are in agreement. There are no substantive differences requiring resolution
before proceeding with the revised investigation.

My only qualification concerns the demonstration-code variable: I favour using
a distinctive variable or marker in each demonstration block, together with a
static check for remaining markers. Simply changing a single global variable
to False could otherwise leave the demonstration mathematics in place unnoticed.

This would be a development diagnostic, not a new runtime gate or administrative
mechanism.

# Revised investigation - findings

I have now examined the actual method.py and VARIANT.json files of all 40
implemented variants, rather than relying on representative examples or the
obsolete template.

The results strongly support your proposed direction.

## 1. A particularly encouraging finding

Of the 40 variants:

- 39 use substantially identical infrastructure-facing entry-point code,
  differing principally in their family and variant identities.
- E_1 is the sole structural exception, retaining its original legacy adapter.

This is much stronger evidence for reusable boilerplate than my earlier
examination of three representative methods.

## 2. Commonality across all current methods

The following assessment is based on the living source code at
265eefaa6aa9faebc148edb95e43df5ed492eee2.

| Family | Variants | Infrastructure interaction | Output |
|---|---:|---|---|
| E_1 | 1 | Legacy adapter | Scores |
| E_2 | 3 | Standard | Scores |
| E_3 | 6 | Standard | Scores |
| E_4 | 6 | Standard | Scores |
| E_6 | 3 | Standard | Scores and probabilities |
| E_7 | 3 | Standard | Scores and probabilities |
| E_8 | 3 | Standard | Scores and probabilities |
| E_9 | 3 | Standard | Scores |
| E_10 | 3 | Standard | Scores |
| E_17 | 3 | Standard | Scores |
| E_18 | 3 | Standard | Scores |
| E_19 | 3 | Standard | Scores |
| Total | 40 | 39 standard, 1 legacy | |

All 40 declarations use the same essential structure, support both games and
specify unordered-set observations.

The 39 standard variants delegate their calculations to their respective family
cores. I have also examined the infrastructure-facing portions of all 11 of
those cores.

There is considerable commonality even within those cores:

- Identity and observation-view validation.
- Fixed variant configuration.
- Extraction of permitted earlier draws.
- Identification of the applicable barrels.
- Insufficient-history handling.
- Construction of the method output.
- Verification of the returned forecast record.

This confirms that the boilerplate should be derived from the living methods
collectively, rather than from any single method or the obsolete template.

## 3. Actual infrastructure interaction flow

Having examined the living engine, the following is a more accurate
representation of the interactions our diagnostics should eventually demonstrate.

Normal successful forecast path - derived from current source code:

    INFRASTRUCTURE - discovery and loading
    Find variant folder -> validate VARIANT.json -> resolve dependencies
    -> calculate fingerprint -> import method.py
                            |
                            v
    INFRASTRUCTURE - prepare inputs
    Construct frozen MethodTask and permitted DrawView containing only earlier draws.
                            |
                            v
    METHOD - compute(task, view)
    Validate identity -> obtain fixed settings -> extract applicable barrel inputs
    -> perform scientific calculation -> return MethodOutput.
                            |
                            v
    INFRASTRUCTURE - readout
    Validate scores -> resolve ties -> construct frozen ranking -> derive TOP and WORST
    -> construct method-facing verification record.
                            |
                            v
    METHOD - verify(task, view, forecast, diagnostic)
    Independently check the scientific calculation against the assembled record.
    Accept or refuse.
                            |
                            v
    INFRASTRUCTURE - subsequent processing
    Record accepted forecast -> score against known outcome -> produce applicable
    research records and reports.

The METHOD portions are where I expect the majority of the useful reusable
boilerplate to reside.

The diagnostics would demonstrate the interactions across those boundaries,
not reproduce the infrastructure's implementation.

## 4. Important findings that the obsolete template could have obscured

The living interface retains several types and fields from the original system,
but not all remain operational.

| Feature | Actual current behaviour |
|---|---|
| Run mode | Retained internally for compatibility; not a new method's concern |
| Order-only rankings | Type exists, but living readout requires scored rankings |
| Native joint ticket selection | Refused by living readout |
| Method diagnostic records | verify() receives None |
| Probability vectors | Accepted by readout and available to verification, but not retained in the current stored forecast content |
| Stochastic seeds | Current methods deterministic; seed infrastructure requires further work for stochastic methods |
| Dates | Current forecast engine constructs views without dates |
| TOP and WORST | Constructed centrally by the engine |

These are important distinctions.

We should not build boilerplate around features merely because their old classes
or functions still exist. Nor should we imply that the boilerplate supports
capabilities the living engine does not yet provide.

In particular, our proposed development diagnostics are entirely separate from
the old method diagnostic-record facility.

This is a further reason to favour your living-code-first approach.

## 5. Location investigation - alongside src

I have now examined the actual discovery, fingerprinting, launching,
installation, copying and backup code.

I recommend your proposed location:

    a_p_r_i_r_DEV/
        src/
        method_template/    Proposed
        tests/
        deploy/

The current infrastructure supports this placement without requiring changes.

| Operation | Effect on proposed template directory |
|---|---|
| Routine method discovery | Outside discovery scope |
| Python import paths used by normal research launcher | Not included |
| Infrastructure fingerprint | Not included |
| Method fingerprints | Not included |
| Make Installable ALL | Not discovered as a method |
| Install into QA or PROD | Not selected |
| Create Tree | Not selected |
| Copy From PROD | Outside software-copy scope |
| DEV tree backup | Included |
| Full project backup | Included |

This gives us a desirable combination: operational isolation, development
accessibility and backup protection.

I would favour retaining this as a DEV-only facility.

## 6. Diagnostics - revised thinking

I now favour three complementary purposes for the diagnostics.

**A - Prove the original boilerplate**

Demonstrate the sequential infrastructure interactions using the actual copyable
template files and very simple demonstration mathematics.

**B - Check a newly developed method**

Verify that the copied and adapted boilerplate interacts correctly with the
infrastructure and contains no remaining demonstration-code markers.

**C - Permanent regression proof**

Detect whether future infrastructure changes have made the template incompatible.

Where practical, these should share the same diagnostic machinery, rather than
requiring three independent implementations.

The existing synthetic testing facilities already provide a good starting point.

I would also favour proving the important alternative interaction paths, not
just a successful forecast: insufficient history, invalid output, verification
refusal, declared mathematical failure and unexpected execution failure.

Those are meaningful interface behaviours that a future developer needs to
understand.

## 7. Demonstration mathematics

My preference is now firmly towards your proposed arrangement.

The boilerplate should contain only enough demonstration science to exercise its
interfaces meaningfully.

That demonstration mathematics should be:

- Very simple and independently checkable.
- Dependent on earlier draws, so the N-1 test is meaningful.
- Capable of producing equal scores to exercise tie handling.
- Clearly bounded by unmistakable comments.
- Identifiable by a distinctive demonstration-only marker.
- Explicitly designated for removal and replacement.

A single common marker convention could be used in every demonstration block.
The new-method diagnostic would search all relevant copied files for any
remaining occurrence.

This is preferable to relying solely on a Boolean variable that could be changed
without actually removing the demonstration code.

## 8. Revised practicality decision

GO - stronger recommendation than previously.

The examination of all 40 variants has increased my confidence considerably.

| Question | Assessment |
|---|---|
| Is there sufficient commonality? | Yes - exceptionally strong |
| Can the template be isolated? | Yes |
| Is the proposed location suitable? | Yes |
| Can existing diagnostic machinery be leveraged? | Yes |
| Is separate dummy-method development necessary? | No |
| Is an engine change necessary for the common current interface? | None identified |
| Is new runtime administration necessary? | No |
| Is this worthwhile for future research? | Definitely |

The investigation was a static examination of every installed variant's entry
point and declaration, the family-core interfaces and relevant living
infrastructure. It was not a complete revalidation of every method's scientific
mathematics or an executed prototype.

No repository files were changed, and no tests were executed.

I recommend we now discuss the scope of a detailed design for the diagnostically
proven boilerplate itself, based primarily on the living code.

I have stopped here, before detailed design or implementation, in accordance
with our agreed revised investigation sequence.

---

Archive note: the preceding statement that no repository files were changed
refers to the investigation before the owner's subsequent instruction to park
its findings. The two Markdown records in this folder are the only newly
created material; no runnable boilerplate or diagnostic has been written.

END.
