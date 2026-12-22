# R-052 stage 3: the data model's diagrams and keys (R-052-DMD), v0.2

Made by `exchange/CLAUDE_WEB_TOOLS/r052/make_dmd.py` from `model_sketch_v0_2.sql`: the tables, keys and references are
read back from SQLite, so nothing here can differ from the SQL. Read with paper A v0.3, section 4. **Nothing was
rendered:** GitHub draws the Mermaid text when this file is opened there, and whether each diagram is legible is for
the owner's eye and the reviewer's.

## 1. How to read it

- `||` exactly one; `|o` none or one; `o{` none or many; `o|` none or one. The parent is on the left.
- A solid line: every joining field is part of the child's primary key (identifying). A dashed line: not.
- A line's label is the reference's number. Section 3 gives both ends of each, field by field, in order.
- The diagrams show what SQL ENFORCES. What the LOADER checks beyond that (exactly two, exactly six) is given apart,
  in section 3, and is not drawn.
- PK, FK and UK mark the fields of the primary key, of a reference and of another unique key, in the table's own field
  order. Section 4 lists every unique key with its fields in order.
- A table drawn in a group it does not belong to is the parent of a table that does; it is shown bare.

## 2. The diagrams, one for each group of tables

### A. the build, the game and its fair reference

```mermaid
erDiagram
    game ||..o{ build : "R01"
    draw ||..o{ build : "R02"
    measure ||..o{ sort : "R03"
    measure ||..o{ event : "R04"
    build {
        INTEGER bld_id PK
        TEXT bld_gam_id FK
        INTEGER bld_last_drw_number FK
    }
    game {
        TEXT gam_id PK
    }
    barrel {
        TEXT bar_id PK
    }
    main_hit_chance {
        INTEGER mhc_hits PK
    }
    division {
        INTEGER dvn_number PK
    }
    measure {
        TEXT mea_id PK
        TEXT mea_field_stem UK
    }
    sort {
        TEXT srt_id PK
        TEXT srt_mea_id FK
        TEXT srt_field_stem UK
    }
    event {
        TEXT evt_id PK
        TEXT evt_same_test_as_mea_id FK
    }
```

### B. the accepted results

```mermaid
erDiagram
    draw ||--o{ drawn_number : "R05"
    barrel ||..o{ drawn_number : "R06"
    results_version {
        INTEGER rsv_version PK, UK
        TEXT rsv_master_sha256 UK
    }
    draw {
        INTEGER drw_number PK
    }
    drawn_number {
        INTEGER dnm_drw_number PK, FK, UK
        TEXT dnm_role PK
        INTEGER dnm_position PK
        TEXT dnm_bar_id FK, UK
        INTEGER dnm_number UK
    }
```

### C. the variants (active ones only)

```mermaid
erDiagram
    variant ||--o{ variant_game : "R07"
    variant {
        TEXT var_identity PK
        TEXT var_family UK
        TEXT var_name UK
    }
    variant_game {
        TEXT vgm_var_identity PK, FK
        TEXT vgm_game PK
    }
```

### D. forecasts and what became of them

```mermaid
erDiagram
    draw ||--o{ forecast : "R08"
    variant ||--o{ forecast : "R09"
    barrel ||--o{ forecast_number : "R10"
    forecast ||--o{ forecast_number : "R11"
    forecast_number ||..o{ ticket_number : "R12"
    forecast ||--o| scoring : "R13"
    scoring ||--o{ ticket_result : "R14"
    barrel ||--o{ method_draw_figure : "R15"
    scoring ||--o{ method_draw_figure : "R16"
    forecast {
        INTEGER fct_drw_number PK, FK
        TEXT fct_var_identity PK, FK
    }
    forecast_number {
        INTEGER fnm_drw_number PK, FK, UK
        TEXT fnm_var_identity PK, FK, UK
        TEXT fnm_bar_id PK, FK, UK
        INTEGER fnm_number PK
        INTEGER fnm_frozen_place UK
    }
    ticket_number {
        INTEGER tkn_drw_number PK, FK, UK
        TEXT tkn_var_identity PK, FK, UK
        TEXT tkn_bar_id PK, FK, UK
        TEXT tkn_type PK, UK
        INTEGER tkn_position PK
        INTEGER tkn_number FK, UK
    }
    scoring {
        INTEGER scg_drw_number PK, FK
        TEXT scg_var_identity PK, FK
    }
    ticket_result {
        INTEGER tkr_drw_number PK, FK
        TEXT tkr_var_identity PK, FK
        TEXT tkr_type PK
    }
    method_draw_figure {
        INTEGER mdf_drw_number PK, FK
        TEXT mdf_var_identity PK, FK
        TEXT mdf_bar_id PK, FK
    }
```

### E. the ranking reports, as reported through a draw

```mermaid
erDiagram
    draw |o..o{ report_inventory : "R17"
    draw ||--o| report_endpoint : "R18"
    report_endpoint ||--o{ report_coverage : "R19"
    draw ||--o| track_ranking : "R20"
    track_ranking ||--o{ track_result : "R21"
    variant ||--o{ track_result : "R22"
    draw ||--o| method_ranking : "R23"
    method_ranking ||--o{ method_result : "R24"
    variant ||--o{ method_result : "R25"
    draw ||--o{ hit_rate : "R26"
    variant ||--o{ hit_rate : "R27"
    event ||--o{ hit_rate : "R28"
    report_inventory {
        INTEGER rin_id PK
        INTEGER rin_reported_to_drw_number FK
    }
    report_setting {
        TEXT rst_name PK
    }
    report_endpoint {
        INTEGER rep_drw_number PK, FK
    }
    report_coverage {
        INTEGER rcv_drw_number PK, FK
        TEXT rcv_kind PK
    }
    track_ranking {
        INTEGER trr_drw_number PK, FK
    }
    track_result {
        INTEGER trk_drw_number PK, FK
        TEXT trk_var_identity PK, FK
        TEXT trk_type PK
    }
    method_ranking {
        INTEGER mtr_drw_number PK, FK
    }
    method_result {
        INTEGER mth_drw_number PK, FK
        TEXT mth_var_identity PK, FK
    }
    hit_rate {
        INTEGER hit_drw_number PK, FK
        TEXT hit_var_identity PK, FK
        TEXT hit_type PK
        TEXT hit_evt_id PK, FK
    }
```

### F. the two OV-1 series, whole and exact

```mermaid
erDiagram
    ov1_series ||--o{ ov1_lambda : "R29"
    ov1_series ||--o{ ov1_line : "R30"
    draw ||--o{ ov1_line : "R31"
    ov1_line ||--o{ ov1_log : "R32"
    ov1_lambda ||--o{ ov1_log : "R33"
    ov1_line ||--o{ ov1_weight : "R34"
    ov1_line ||--o{ ov1_member : "R35"
    ov1_line ||--o{ ov1_computed_in : "R36"
    ov1_series {
        TEXT ovs_id PK
    }
    ov1_lambda {
        TEXT ovd_ovs_id PK, FK
        INTEGER ovd_index PK
    }
    ov1_line {
        TEXT ovl_ovs_id PK, FK
        INTEGER ovl_drw_number PK, FK
    }
    ov1_log {
        TEXT ovg_ovs_id PK, FK
        INTEGER ovg_drw_number PK, FK
        INTEGER ovg_ovd_index PK, FK
    }
    ov1_weight {
        TEXT ovw_ovs_id PK, FK
        INTEGER ovw_drw_number PK, FK
        INTEGER ovw_number PK
    }
    ov1_member {
        TEXT ovm_ovs_id PK, FK
        INTEGER ovm_drw_number PK, FK
        TEXT ovm_variant_identity PK
    }
    ov1_computed_in {
        TEXT ovc_ovs_id PK, FK
        INTEGER ovc_drw_number PK, FK
        TEXT ovc_role PK
    }
```

### G. tracing, and the dictionary

```mermaid
erDiagram
    variant |o..o{ source_file : "R37"
    draw |o..o{ source_file : "R38"
    source_file {
        TEXT sfl_path PK
        TEXT sfl_var_identity FK
        INTEGER sfl_drw_number FK
    }
    dictionary {
        TEXT dic_table PK
        TEXT dic_field PK
    }
    supplied_object {
        TEXT sob_name PK
    }
```

## 3. Every enforced reference, both ends, in order

For each: the parent and the child; how many parents a child has and how many children a parent may have, AS SQL
ENFORCES IT; whether it is identifying; each pair of joining fields in sequence, parent = child; and, where there is
one, the cardinality the loader checks.

**R01. `game` to `build`.** A child has exactly one parent; a parent has none or many
  children. Not identifying.
  - `gam_id` = `bld_gam_id`

**R02. `draw` to `build`.** A child has exactly one parent; a parent has none or many
  children. Not identifying.
  - `drw_number` = `bld_last_drw_number`

**R03. `measure` to `sort`.** A child has exactly one parent; a parent has none or many
  children. Not identifying.
  - `mea_id` = `srt_mea_id`

**R04. `measure` to `event`.** A child has exactly one parent; a parent has none or many
  children. Not identifying.
  - `mea_id` = `evt_same_test_as_mea_id`

**R05. `draw` to `drawn_number`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `drw_number` = `dnm_drw_number`
  - The loader checks: every number of each role for a draw through N; none at N + 1.

**R06. `barrel` to `drawn_number`.** A child has exactly one parent; a parent has none or many
  children. Not identifying.
  - `bar_id` = `dnm_bar_id`

**R07. `variant` to `variant_game`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `var_identity` = `vgm_var_identity`
  - The loader checks: one for each game the declaration supports; this game among them.

**R08. `draw` to `forecast`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `drw_number` = `fct_drw_number`
  - The loader checks: none before any variant is due.

**R09. `variant` to `forecast`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `var_identity` = `fct_var_identity`
  - The loader checks: exactly one for every draw from its first target through N + 1; none before.

**R10. `barrel` to `forecast_number`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `bar_id` = `fnm_bar_id`

**R11. `forecast` to `forecast_number`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `fct_drw_number` = `fnm_drw_number`
  - `fct_var_identity` = `fnm_var_identity`
  - The loader checks: every number of every barrel under a FORECAST; none under a NO_FORECAST.

**R12. `forecast_number` to `ticket_number`.** A child has exactly one parent; a parent has none or many
  children. Not identifying.
  - `fnm_drw_number` = `tkn_drw_number`
  - `fnm_var_identity` = `tkn_var_identity`
  - `fnm_bar_id` = `tkn_bar_id`
  - `fnm_number` = `tkn_number`
  - The loader checks: a number is in the TOP ticket, in the WORST ticket, or in neither.

**R13. `forecast` to `scoring`.** A child has exactly one parent; a parent has none or one
  children. Identifying.
  - `fct_drw_number` = `scg_drw_number`
  - `fct_var_identity` = `scg_var_identity`
  - The loader checks: exactly one for a FORECAST through N; none for a NO_FORECAST; none at N + 1.

**R14. `scoring` to `ticket_result`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `scg_drw_number` = `tkr_drw_number`
  - `scg_var_identity` = `tkr_var_identity`
  - The loader checks: exactly two: TOP and WORST.

**R15. `barrel` to `method_draw_figure`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `bar_id` = `mdf_bar_id`

**R16. `scoring` to `method_draw_figure`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `scg_drw_number` = `mdf_drw_number`
  - `scg_var_identity` = `mdf_var_identity`
  - The loader checks: exactly one for each barrel of the game.

**R17. `draw` to `report_inventory`.** A child has none or one parent; a parent has none or many
  children. Not identifying.
  - `drw_number` = `rin_reported_to_drw_number`

**R18. `draw` to `report_endpoint`.** A child has exactly one parent; a parent has none or one
  children. Identifying.
  - `drw_number` = `rep_drw_number`

**R19. `report_endpoint` to `report_coverage`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `rep_drw_number` = `rcv_drw_number`
  - The loader checks: exactly three: one for each kind of CSV.

**R20. `draw` to `track_ranking`.** A child has exactly one parent; a parent has none or one
  children. Identifying.
  - `drw_number` = `trr_drw_number`

**R21. `track_ranking` to `track_result`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `trr_drw_number` = `trk_drw_number`
  - The loader checks: two for each INCLUDED variant due by that draw; none if all were omitted.

**R22. `variant` to `track_result`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `var_identity` = `trk_var_identity`

**R23. `draw` to `method_ranking`.** A child has exactly one parent; a parent has none or one
  children. Identifying.
  - `drw_number` = `mtr_drw_number`

**R24. `method_ranking` to `method_result`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `mtr_drw_number` = `mth_drw_number`
  - The loader checks: one for each included variant due by that draw; none if all were omitted.

**R25. `variant` to `method_result`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `var_identity` = `mth_var_identity`

**R26. `draw` to `hit_rate`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `drw_number` = `hit_drw_number`

**R27. `variant` to `hit_rate`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `var_identity` = `hit_var_identity`

**R28. `event` to `hit_rate`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `evt_id` = `hit_evt_id`
  - The loader checks: every event of the game for each track in a loaded hit-rate CSV.

**R29. `ov1_series` to `ov1_lambda`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovs_id` = `ovd_ovs_id`
  - The loader checks: exactly six.

**R30. `ov1_series` to `ov1_line`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovs_id` = `ovl_ovs_id`
  - The loader checks: every line of the file; none where the file is a header alone.

**R31. `draw` to `ov1_line`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `drw_number` = `ovl_drw_number`

**R32. `ov1_line` to `ov1_log`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovl_ovs_id` = `ovg_ovs_id`
  - `ovl_drw_number` = `ovg_drw_number`
  - The loader checks: exactly six, on a line whose factor is one as on any other.

**R33. `ov1_lambda` to `ov1_log`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovd_ovs_id` = `ovg_ovs_id`
  - `ovd_index` = `ovg_ovd_index`
  - The loader checks: one for each line of the series.

**R34. `ov1_line` to `ov1_weight`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovl_ovs_id` = `ovw_ovs_id`
  - `ovl_drw_number` = `ovw_drw_number`
  - The loader checks: exactly one for each number of the main barrel.

**R35. `ov1_line` to `ov1_member`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovl_ovs_id` = `ovm_ovs_id`
  - `ovl_drw_number` = `ovm_drw_number`
  - The loader checks: the cohort as stored.

**R36. `ov1_line` to `ov1_computed_in`.** A child has exactly one parent; a parent has none or many
  children. Identifying.
  - `ovl_ovs_id` = `ovc_ovs_id`
  - `ovl_drw_number` = `ovc_drw_number`
  - The loader checks: the audit's roles as stored.

**R37. `variant` to `source_file`.** A child has none or one parent; a parent has none or many
  children. Not identifying.
  - `var_identity` = `sfl_var_identity`

**R38. `draw` to `source_file`.** A child has none or one parent; a parent has none or many
  children. Not identifying.
  - `drw_number` = `sfl_drw_number`

## 4. Every unique key, fields in order

- `build`: primary key (bld_id).
- `game`: primary key (gam_id).
- `barrel`: primary key (bar_id).
- `main_hit_chance`: primary key (mhc_hits).
- `division`: primary key (dvn_number).
- `measure`: primary key (mea_id); also unique: (mea_field_stem).
- `sort`: primary key (srt_id); also unique: (srt_field_stem).
- `event`: primary key (evt_id).
- `results_version`: primary key (rsv_version); also unique: (rsv_version, rsv_master_sha256).
- `draw`: primary key (drw_number).
- `drawn_number`: primary key (dnm_drw_number, dnm_role, dnm_position); also unique: (dnm_drw_number, dnm_bar_id,
  dnm_number).
- `variant`: primary key (var_identity); also unique: (var_family, var_name).
- `variant_game`: primary key (vgm_var_identity, vgm_game).
- `forecast`: primary key (fct_drw_number, fct_var_identity).
- `forecast_number`: primary key (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_number); also unique:
  (fnm_drw_number, fnm_var_identity, fnm_bar_id, fnm_frozen_place).
- `ticket_number`: primary key (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_position); also unique:
  (tkn_drw_number, tkn_var_identity, tkn_bar_id, tkn_type, tkn_number).
- `scoring`: primary key (scg_drw_number, scg_var_identity).
- `ticket_result`: primary key (tkr_drw_number, tkr_var_identity, tkr_type).
- `method_draw_figure`: primary key (mdf_drw_number, mdf_var_identity, mdf_bar_id).
- `report_inventory`: primary key (rin_id).
- `report_setting`: primary key (rst_name).
- `report_endpoint`: primary key (rep_drw_number).
- `report_coverage`: primary key (rcv_drw_number, rcv_kind).
- `track_ranking`: primary key (trr_drw_number).
- `track_result`: primary key (trk_drw_number, trk_var_identity, trk_type).
- `method_ranking`: primary key (mtr_drw_number).
- `method_result`: primary key (mth_drw_number, mth_var_identity).
- `hit_rate`: primary key (hit_drw_number, hit_var_identity, hit_type, hit_evt_id).
- `ov1_series`: primary key (ovs_id).
- `ov1_lambda`: primary key (ovd_ovs_id, ovd_index).
- `ov1_line`: primary key (ovl_ovs_id, ovl_drw_number).
- `ov1_log`: primary key (ovg_ovs_id, ovg_drw_number, ovg_ovd_index).
- `ov1_weight`: primary key (ovw_ovs_id, ovw_drw_number, ovw_number).
- `ov1_member`: primary key (ovm_ovs_id, ovm_drw_number, ovm_variant_identity).
- `ov1_computed_in`: primary key (ovc_ovs_id, ovc_drw_number, ovc_role).
- `source_file`: primary key (sfl_path).
- `dictionary`: primary key (dic_table, dic_field).
- `supplied_object`: primary key (sob_name).

## 5. Joins that are real and not enforced

- `forecast, scoring` to `results_version`, on the results version and its SHA-256, together. Not enforced: a repaired
  ledger can lack an old version; the gap is shown (v_results_version_unmatched), never invented.
- `ov1_member` to `variant`, on ovm_variant_identity = var_identity. Not enforced: an old cohort can name a variant
  since retired, which has no row here (the owner's express exception).
- `ticket_result` to `track_result`, on draw, variant and type. Not enforced: a draw's own result beside the report
  through that draw: related, neither the other's parent.
- `ticket_result` to `division`, on tkr_division = dvn_number. Not enforced: 0 means scored and no prize, and is no
  division.
- `track_result, method_result` to `measure, sort`, on by the field's name; the tall views make it a value. Not
  enforced: the measure is in the field's name.
- `hit_rate` to `report_coverage`, on hit_drw_number = rcv_drw_number, with rcv_kind HIT_RATES. Not enforced: the kind
  is a constant of the table, not a field of it.
- `variant_game` to `game`, on vgm_game = gam_id. Not enforced: the other game has no row in this game's database.
- `build` to `results_version`, on bld_rsv_version = rsv_version. Not enforced: checked by the loader at acceptance.

## 6. The supplied views: what each reads, and its logical key

```mermaid
flowchart LR
    draw --> v_draw_wide
    drawn_number --> v_draw_wide
    drawn_number --> v_draw_sorted
    variant --> v_target_coverage
    draw --> v_target_coverage
    forecast --> v_target_coverage
    scoring --> v_target_coverage
    forecast_number --> v_forecast_number_hit
    draw --> v_forecast_number_hit
    drawn_number --> v_forecast_number_hit
    ticket_number --> v_ticket_number_hit
    v_forecast_number_hit --> v_ticket_number_hit
    ticket_result --> v_track_division_wins
    track_result --> v_track_measure
    forecast --> v_results_version_unmatched
    scoring --> v_results_version_unmatched
    results_version --> v_results_version_unmatched
```

- `v_draw_wide` (vdw): a draw on one row, its numbers in recorded order. Logical key: vdw_drw_number. Reads: draw,
  drawn_number.
- `v_draw_sorted` (vds): a draw's main numbers in rising order, as a score line has them. Logical key: vds_drw_number,
  vds_sorted_place. Reads: drawn_number.
- `v_target_coverage` (vtc): every variant at every draw: what is there, and what should be. Logical key:
  vtc_drw_number, vtc_var_identity. Reads: variant, draw, forecast, scoring.
- `v_forecast_number_hit` (vfh): every number of every FORECAST, and what the draw made of it. Logical key:
  vfh_drw_number, vfh_var_identity, vfh_bar_id, vfh_number. Reads: forecast_number, draw, drawn_number.
- `v_ticket_number_hit` (vth): the same for the numbers of a TOP or WORST ticket, in its order. Logical key:
  vth_drw_number, vth_var_identity, vth_bar_id, vth_type, vth_position. Reads: ticket_number, v_forecast_number_hit.
- `v_track_division_wins` (vdv): a track's prizes by division, over all its scored draws. Logical key:
  vdv_var_identity, vdv_type, vdv_division. Reads: ticket_result.
- `v_track_measure` (vtm): the tall view: one row for each track, draw and measure. Logical key: vtm_drw_number,
  vtm_var_identity, vtm_type, vtm_mea_id (and the sort, for a ranking). Reads: track_result.
- `v_results_version_unmatched` (vru): a forecast or score whose results version has no ledger line. Logical key:
  vru_record, vru_drw_number, vru_var_identity. Reads: forecast, scoring, results_version.

A view stores nothing and has no enforced key; its logical key is what makes one of its rows. Paper A, section 6,
names the further views that are written at stage 4.

END.
