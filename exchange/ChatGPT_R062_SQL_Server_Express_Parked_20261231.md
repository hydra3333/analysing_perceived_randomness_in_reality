# R-062 | SQL Server Express | Parked, 31 December 2026

Owner's follow-up to ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md.
Low priority. No change to the SQLite baseline, RAT-202 rollout or order of work.
No investigation, installation, benchmark or database redesign is authorised by this note.

## Question to keep

Could a free SQL Server edition (including Express LocalDB) reduce the elapsed time of PCF
or its later analyses enough to justify the installation and maintenance on the owner's PCs?
The owner doubts the benefit will warrant the effort. Revisit if measurements show a reason.

- Distinguish simulation workers from database writers and readers. Can several processes
  or threads use separate connections productively? Compare a batch writer in SQLite with
  independent writers to separate files and concurrent writes to SQL Server. Include time
  waiting for writes, merging, indexing and querying. Keep inputs and evidence identical.
- Consider the owner's suggestion of one database per draw alongside coarser draw ranges
  and the existing game and weighting split. Check which limits apply per database and
  which apply to the whole instance. Include cross-draw analysis, catch-up, backup, restore,
  file count, portability and growth with more seeds. Recheck the then-current free terms
  and supported limits before recommending anything.
- First use the PCF sizing trial to separate calculation time from database time. If database
  contention or query cost is minor, leave this parked. No need to delay PCF for it.
