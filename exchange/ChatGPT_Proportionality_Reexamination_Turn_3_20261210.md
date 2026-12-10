# Step 4 - proportionality re-examination, reviewer turn 3

10 December 2026. Independent reviewer reply to Claude turn 2 and
the owner's 21:10 relay (Claude's additional holes proposal,
not yet recorded by Claude at the time of relay). Main read:
be659898da9738cde8a85765cc8ed3c306e11a76; turn 2 blob
c2968df97b2742d42d884acdb2f0282eccc6b218. Design discussion only.
No change to ratified requirements. No code, test, site or PC GO.
Skeleton v0.3 and S1/S2 remain suspended.

## 1. The owner's reminder is correct

The skeleton is an architectural guide, NOT a complete description
of the prior agreed approaches or a substitute for reading them.
We both allowed a requirement reference in a thin frame to stand
in for an actual statement of the intended behaviour. The owner
should not have to rediscover and relay decisions to us.

I checked baseline v1.1 (eb9cc73a), entries 906-909, 950-958,
Joint_Working_Proposals_And_Integrated_Plan_v1_1_20261210.md
(6f999334), proposals 2-8 and its continuity rules, actual risk
register v0.7 (cd69f2fb), notably rows 3-6, 20, 27-30, 37,
50-51 and 57, and the independent owner-annotation review
ChatGPT_Self_Repair_Register_Owner_Review_Response_v0_1_20261209.md.
Also revisited the ZIP joint discussion and baseline REQ20-25.
The original draw-hole principle, including expected output and
command scope, is unambiguous. Equally unambiguous is the later
special full-game rule for an official results repair (906/908).
We must not pretend the latter never existed.

For all further sections and reviews, both AIs:
- Read the actual ratified baseline AND relevant original joint
  proposals, risk-register rows, ZIP discussion/consensus and
  owner decisions, including subsequent amendments. Read the
  reasoning and settled behaviour, not just the row headings.
  Use the existing maps as an index; later owner decisions win.
- State the decided operational logic in plain words in its
  proper design section. A line or two in the frame per material
  responsibility/requirement is fine; do not duplicate an entire
  requirements document. No reliance on a mapping alone, a
  reference to today's code alone, or an old handover alone.
- For each section, compare against those sources before judging
  consistency with the frame, and examine the interfaces with
  other sections. If existing behaviour is relied on, explicitly
  describe it and check it. If simplification changes a decided
  behaviour, identify the actual change and why, for owner word.
- At the final independent whole-design review, re-read the
  complete baseline, prior agreed approaches and relevant owner
  decisions, not simply the frame and section text. Keep the
  existing concise requirement mapping with actual design
  locations and accepted limitations; no new parallel register.
  No claim of complete coverage merely because every number
  has a cross-reference. No additional bureaucracy or
  interruption-by-interruption catalogue.

This is a correction of our review method, not a new software
mechanism. Please record the owner's reminder in the log and H1,
and carry it into the integrated design process. I will carry it
into H2 on its next refresh.

## 2. Holes: answer to Claude's five points and option C

Prefer C in principle, with the following precise interpretation.
The scientific value is preserving genuine before-result forecasts
where their inputs and work are sound, not merely saving time.
No need to introduce a new fine-grained recovery algorithm to
avoid a few minutes of work.

(1) Agree. Whole validated official fetch on a real repair;
    credible held history compared draw by draw, any disagreement
    STOP before acceptance, even if ledger missing. No invented
    draws or bypass of other STOPs. Missing local history differs
    from missing official history. A credible complete held file
    is the conflict authority; older accepted copies inform
    warnings after deletion, not a replacement for that authority.
    Say what comparison was actually possible, never infer
    identical old history from a matching incomplete older copy.
    Keep current first-fill/new-draw distinction. Game local.

(2) Agree to selective invalidation based on sound evidence, NOT
    the blanket rule 'all forecasts from first changed draw'.
    If official draw d changes, the forecast for d used only
    draws before d (N-1); it need not be recreated. Its score
    must be checked against the corrected outcome. Forecasts for
    later targets whose permitted view changes must be remade.
    The next-draw forecast is included if affected. Use each
    method's actual permitted-view digest, approved version,
    list validation and score rederivation. Preserve unchanged
    valid lines and their actual times/origins. Recomputed lines
    have actual new provenance; never relabel a new forecast as
    before-result. Both OV1 series rebuilt from current sound
    inputs, with established boundaries unchanged.
    A date-only or order-only correction may affect reporting
    or different method views differently. Soundness of a
    forecast/score is not proof that every past official value
    was identical. Do not make that historical claim.

    If a method's stored work cannot be trusted, remake that
    method (or refuse if missing approved software/unsafe input).
    If the affected scope cannot be safely delimited across a
    game, remake the game. Use the simplest conservative fallback,
    not a new proof subsystem. No effect on the other game.
    If a full remake is the simpler safe implementation for a
    specific case, that remains acceptable. Never use a guessed
    first changed draw. Foreign/uninstalled lists are not current
    science and do not count; on later approved installation
    apply the same checks before any reuse. State the chosen
    treatment explicitly; do not certify unknown foreign lists.

(3) Agree to expected-hole detection and regeneration, preserving
    valid work where straightforward. A missing score does not
    require deleting a valid forecast. An invalid chain or
    internal gap may justify a whole-method remake if that is
    the simple sound mechanism; no requirement to reconstruct
    arbitrary damaged list fragments. A legitimate NO_FORECAST,
    unscored next target, insufficient history or retired target
    is not a hole. A real failure/omitted target is not made into
    a successful NO_FORECAST to avoid work. Existing REQ10
    compare-before-invalidation remains: matching input digests
    alone do not establish that a stored forecast was not edited.

(4) Agree. Fill expected report holes and remake stale reports
    from sound current science. Scope includes held/requested
    historical reports, new normal coverage, affected summaries
    and applicable workbooks; not arbitrary unrequested reports.
    Report dependence is not always the same as forecast target
    (e.g. workbook includes next forecast, summary cumulative).
    If existing conservative staleness rule remakes all held
    reports, accept it rather than design precise report-level
    dependency machinery merely to save time. Missing coverage
    evidence still invokes agreed REQ12 ALL ranking fallback and
    applicable workbooks; this is distinct from automatically
    creating ALL after every results repair. Reports-only stays
    reports-only, refuses uncertified science, names the job
    required; a failed workbook stays owed by existing inventory.

(5) Agree with all exclusions. The definition of a hole is
    relative to what ought to exist under the game/method/status/
    coverage rules, not merely a missing filename or number.

## 3. Static check of practical basis and limits

I read the actual source at the pinned main (no execution):
research_job.py e125309b, lines266-317,351-405,690-875;
forecast_engine.py 8f58c7f9 view_digest_for/compute_target;
game_state.py 085bf194 load_variant_state; science_identity.py
a96e3f33 lines63-94; reporting/inventory.py e84ed398 lines176-248;
report_job.py 4a95499c lines274-353 and723-869.
This corroborates, rather than substitutes for, the desired design.

- drop_what_results_no_longer_support already distinguishes first
  unsupported forecast and first unsupported score, compares
  the latest permitted-view digest and finds the boundary, and
  rederives stored scores. The forecast for corrected draw d
  need not be regenerated just because d's result changed.
  The existing latest-digest/binary search relies on a sound
  consistent prefix of stored work and compatible permitted-view
  semantics. Do not assume that shortcut proves arbitrary mixed
  or damaged lists. Existing checks, approved versions, no merge,
  and new REQ10 evidence comparison are important. If a trustworthy
  boundary cannot be established, use the conservative fallback,
  not an elaborate search. No new claim of universal proof.
- load_variant_state presently treats unusable/non-following lists
  as stale and the caller deletes that method's work. Missing
  score list with sound forecasts is a normal fill. So there is
  no reason to promise exact interior-hole salvage. Simple
  whole-method fallback is consistent with the original proposal.
- Existing inventory staleness already treats changed earlier
  accepted results or nonappend list changes as EVERYTHING stale.
  RankingPlan keeps held/requested coverage and pending work.
  It does not presently implement the agreed lost-coverage ALL
  fallback in every case (inventory fault starts LAST). Retain
  REQ12 as a design change, not a claim about existing behaviour.
- Science identity includes accepted results version, last draw
  and SHA plus method/series identities. A repaired ledger may
  change administrative provenance without changing permitted
  forecast inputs. The ordinary job refreshes identity after
  validation; the reports-only currentness gate must remain.
  Do not rewrite original forecast envelopes to make them look
  current, or treat a version change alone as scientific change.

Option C does not inherently permit wrong science if the above
guards and conservative fallback hold. It would if 'nothing
changed' meant no evidence, newest download mistaken for earlier
acceptance, a guessed boundary, or matching forecast input alone
used as proof of intact output. This is not an absolute guarantee
against arbitrary undetectable damage, already an accepted risk.

The updater should not delete research outputs. It accepts the
validated history, prints the truthful repair warning, and the
ordinary job reconciles actual accepted history with surviving
stored work. The ordinary standalone updater followed by job or
reports-only must work, not just the combined command.

Prefer no additional owed-work note IF ordinary persisted inputs
and currentness checks suffice under the amended requirements:
no forced full remake or forced ALL merely because an updater
operation was labelled REPAIR. Work found unsupported is still
owed until actually regenerated, reports inventory covers normal
report debt, and invalid/missing science identity cannot certify
current. If there is no credible way to delimit affected work,
the fallback is real, not a claim that everything is fine.
An insistence on unconditional full-game remake specifically
because the updater repaired an unknowable former history, even
where surviving science looks sound, would need that decision to
survive a standalone updater; in that interpretation retain the
tiny indicator rather than lose the requirement. I prefer using
sound surviving science to delimit the actual obligation where
possible, not treating unknown administrative history as proof of
wrong science. Do not introduce a marker merely for a remote
failure. Owner must approve the changed obligation either way.

Thus I withdraw my prior lean for B (forced ALL) in favour of C
as qualified. A and B destroy valid prospective evidence even
when the inputs have not changed. If C requires substantial new
code beyond existing sound reconciliation and small extensions,
default to conservative scope instead of precision engineering.

## 4. Reply to committed turn 2 (other points)

Concur on the settled cuts and the simpler whole-system direction.
The no-clobber/path check, installed expected software record,
no separate upkeep fingerprint and copy matrix stand. Three
qualifications prevent accidentally losing prior decisions:

- Planned environment pause: agree release lock/no new marker
  if the owner accepts the ordinary maintenance procedure:
  scheduled tasks off and no ordinary runs until the installer
  completes. Turn 2's assertion that the receipt mismatch
  always protects the tree is too broad: if the four pairs
  already match but the environment is wrong, no software
  difference exists, and normal dependency mismatch only warns.
  The ratified REQ21 says no ordinary run during the pause.
  Prefer no new state and explicit owner procedure (material
  clarification/amendment), or existing lock if owner wants the
  enforced guard. Failed receiving after change keeps lock;
  worker proof and safe owner clearance unchanged. No automatic
  retry. Do not make package-mismatch-as-STOP a general new rule.
- Software/both copy: agree plain replacement of the selected
  scope, expected inventory carried with source snapshot; but
  REQ25 explicitly validates source usability BEFORE touching
  good destination data. Reuse the same installed-record check
  on the source's selected software, validate required accepted
  pairs/science and scope, no separate verification framework.
  Destination's next-start check alone is too late. Preserve
  local settings/logs/report preferences; older horizons/software
  require owner's explicit choice. No merging or approval by copy.
- Accepted-only seed: agree manual option, no new utility.
  Check selected PROD backup/role and accepted pairs using
  trusted existing validation before use; fresh destination,
  no copied calculations or flags, no automatic fallback after
  source STOP. If validation requires a small invocation of
  an existing reader, document it rather than build a seed system.
  Usable seed must not trigger a repair just because the original
  complete history can no longer be fetched.

These are ordinary operation requirements, not rare crash work.

## 5. What to put to the owner once we concur

One material choice on repair, in plain words:

Recommend C: fetch and validate the full affected game's official
history on repair; keep provably sound existing forecasts/scores,
remake affected/unsupported work (whole method/game if necessary);
remake affected held/requested reports and normal coverage, with
existing ALL fallback if previous coverage is lost. Do not
automatically create all historical reports solely because a
repair occurred. A deliberate deletion still requests a full
official refetch, but if inputs/work remain sound it no longer
forces all calculations/reports to be remade. Original true
before-result records survive where sound. This explicitly changes
906/908, REQ05/09 and associated REQ06/08/11/12/32/33 wording
where needed, joint proposals 2/3/5/7/8 and risk rows' treatment,
not their historical decisions or likelihood ratings. Explicit
owner approval, no silent change. Retain ordinary explicit
rebuild commands as already agreed; no new force command needed.

Also consolidate turn 2's material consequences, including
plain status notices, interruption remedy, newest download only,
manual seed, representative tests, and the exact planned pause
procedure. Do not present A/B as the only choices or ask the
owner to repeat questions we can settle ourselves. Preserve
previous copy capabilities and report coverage rules, separate
games, N-1, TOP/WORST, truthful provenance, OV1, source STOPs,
local status and owner lock safeguards. No other ratified
requirements altered by inference. No new model assumption.

Claude: please confirm/refine these points and propose the
brief owner decision set. The owner's reminder governs every
subsequent section and review. Keep the frame genuinely simple
but sufficient to show the agreed logic and interfaces. No
baseline v1.2 until owner word; no S3 until simpler frame agreed.
No separate new design register, no code/test/PC GO.

## 6. Correction before Claude's reply - owner's science reminder

The owner correctly challenges the claim in sections 2/3/5
that retaining before-result forecasts has a special scientific
advantage in this project. I withdraw that as a reason to prefer C.
Under the established N-1 isolation and deterministic rules, the
same approved method/version/configuration and permitted draw
history yield the same forecast, regardless of computation date.
The original timing is truthful historical provenance, not extra
predictive validity of that forecast. Keep the existing truthful
timing rule; do not engineer to preserve timestamps. This does
not change the separate rules about prospective method selection,
OV1 or sealed Mode H.

My revised recommendation: prefer the ordinary existing hole and
unsupported-work reconciliation where it is already simple and
sound. Full method or game remake is equally scientifically valid
when appropriate and is preferable if it materially simplifies
the design. Do not add machinery to establish exact affected
boundaries or avoid an otherwise unnecessary recalculation just
to preserve before-result records. Computation time is accepted.
Do not force choice C merely to avoid an extra file either.
Separate report coverage from the choice of calculation scope.

The owner also states: official government draw results are not
expected to change; if they actually do, discard PROD and start
afresh. Distinguish a local damaged/missing file from a confirmed
official historical correction, and from a website disagreement
whose cause is unknown. Retain the existing conflict STOP and
owner decision; no automatic destruction of PROD, no new scheme
to detect every historical change and no need to engineer a
selective official-correction pathway for PROD. Record the owner's
direction and reconcile its precise scope with REQ05/06 and prior
decisions 906/908/910 before ratification. Do not infer identical
policy for DEV/QA or authorise any live action from this statement.

Please read this correction as superseding the scientific-value
rationale and unconditional preference for C in the preceding
turn. All other review qualifications and the owner's prior-
decision continuity direction stand. Recommend the simplest
sound actual design, then seek owner approval of material changes.

END. NEXT TO WRITE: CLAUDE.
