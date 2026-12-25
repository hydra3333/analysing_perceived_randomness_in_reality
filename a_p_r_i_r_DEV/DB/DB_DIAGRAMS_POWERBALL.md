# The diagrams and keys of POWERBALL's results database

Definition version 4. Made by DEV's tool `deploy/db_documents.py` from `system/definition_POWERBALL.sql`, read back
from SQLite; never edited by hand. What each field means is in `DB_FIELD_REPORT_POWERBALL.md`; how to work in a
database is in `DB_README.md`. GitHub draws the diagrams when this file is opened there; a plain text editor shows
their text.

## 1. How to read it

- `||` exactly one; `|o` none or one; `o{` any number; `o|` none or one. The parent is on the left.
- A solid line: every joining field is part of the child's primary key (identifying). A dashed line: not.
- A line's label is the reference's number and the fields it joins, the parent's first. Under each diagram is every
  reference in it again, in words, with what each end can have.
- The diagrams show what SQLite ENFORCES. What the build makes sure of beyond that (exactly two, exactly six) is said
  under the diagram, and is not drawn.
- PK, FK and UK mark the fields of the primary key, of a reference (a foreign key) and of another unique key, in the
  table's own field order. Section 4 gives each key's own order.
- Some fields have a few plain words beside them, and some diagrams a list above them, in the owner's own terms: a
  ticket is a prediction, and "as at" a draw is a report that runs through it.
- Every box is a table. The supplied views are drawn apart, in section 6.
- A table drawn in a group that is not its own is the parent of a table there; it is shown without fields.

## 2. The whole model, names only

An arrow goes from a parent to its child. `barrel`, `draw` and `variant` are parents of tables in several groups;
their children are listed below, not drawn. A table that is not here has no arrow to show.

```mermaid
flowchart LR
    game --> build
    measure --> sort
    measure --> event
    forecast --> forecast_number
    forecast_number --> ticket_number
    forecast --> scoring
    scoring --> ticket_result
    scoring --> method_draw_figure
    report_endpoint --> report_coverage
    track_ranking --> track_result
    method_ranking --> method_result
    event --> hit_rate
    ov1_series --> ov1_lambda
    ov1_series --> ov1_line
    ov1_line --> ov1_log
    ov1_lambda --> ov1_log
    ov1_line --> ov1_weight
    ov1_line --> ov1_member
    ov1_line --> ov1_computed_in
    supplied_object --> dictionary
```

- `barrel` is a parent of: drawn_number, forecast_number, method_draw_figure.
- `draw` is a parent of: build, drawn_number, forecast, report_endpoint, track_ranking, method_ranking, hit_rate,
  ov1_line, source_file.
- `variant` is a parent of: variant_game, forecast, track_result, method_result, hit_rate, source_file.

## 3. The tables in detail: each group's keys and references

### A. the build, the game and its fair reference

#### `build`, `game`

```mermaid
erDiagram
    game ||..o| build : "R01<br/>gam_id = bld_gam_id"
    draw ||..o| build : "R02<br/>drw_number = bld_last_drw_number"
    build {
        INTEGER bld_id PK
        TEXT bld_gam_id FK
        INTEGER bld_last_drw_number FK
    }
    game {
        TEXT gam_id PK
    }
```

**R01. `game` to `build`.** A child has exactly one parent; a parent has at most one child (the child table holds one
row at most). Not identifying.

- `gam_id` = `bld_gam_id`

**R02. `draw` to `build`.** A child has exactly one parent; a parent has at most one child (the child table holds one
row at most). Not identifying.

- `drw_number` = `bld_last_drw_number`

#### `measure`, `sort`, `event`

```mermaid
erDiagram
    measure ||..o{ sort : "R03<br/>mea_id = srt_mea_id"
    measure ||..o{ event : "R04<br/>mea_id = evt_same_test_as_mea_id"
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

**R03. `measure` to `sort`.** A child has exactly one parent; a parent has any number of children. Not identifying.

- `mea_id` = `srt_mea_id`

**R04. `measure` to `event`.** A child has exactly one parent; a parent has any number of children. Not identifying.

- `mea_id` = `evt_same_test_as_mea_id`

#### `barrel`, `main_hit_chance`, `division`

```mermaid
erDiagram
    barrel {
        TEXT bar_id PK
    }
    main_hit_chance {
        INTEGER mhc_hits PK
    }
    division {
        INTEGER dvn_number PK
    }
```

### B. the accepted results

#### `draw`, `drawn_number`

In plain words:

- `draw`: a draw record, drawn or yet to be drawn.
- `drawn_number`: the official as-drawn draw results, a number a row; never a predicted number.

```mermaid
erDiagram
    draw ||--o{ drawn_number : "R05<br/>drw_number = dnm_drw_number"
    barrel ||..o{ drawn_number : "R06<br/>bar_id = dnm_bar_id"
    draw {
        INTEGER drw_number PK "a draw record"
    }
    drawn_number {
        INTEGER dnm_drw_number PK, FK, UK
        TEXT dnm_role PK
        INTEGER dnm_drawn_order PK
        TEXT dnm_bar_id FK, UK
        INTEGER dnm_number UK "an official drawn number"
    }
```

**R05. `draw` to `drawn_number`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `drw_number` = `dnm_drw_number`
- The build makes sure of: every number of each role for a draw through N; none at N + 1.

**R06. `barrel` to `drawn_number`.** A child has exactly one parent; a parent has any number of children. Not
identifying.

- `bar_id` = `dnm_bar_id`

#### `results_version`

```mermaid
erDiagram
    results_version {
        INTEGER rsv_version PK, UK
        TEXT rsv_master_sha256 UK
    }
```

### C. the variants (active ones only)

#### `variant`, `variant_game`

In plain words:

- `variant`: a per-method variant.

```mermaid
erDiagram
    variant ||--o{ variant_game : "R07<br/>var_identity = vgm_var_identity"
    variant {
        TEXT var_identity PK "a per-method variant"
        TEXT var_family UK
        TEXT var_name UK
    }
    variant_game {
        TEXT vgm_var_identity PK, FK
        TEXT vgm_game PK
    }
```

**R07. `variant` to `variant_game`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `var_identity` = `vgm_var_identity`
- The build makes sure of: one for each game the declaration supports; this game among them.

### D. forecasts and what became of them

#### `forecast`, `forecast_number`, `ticket_number`, `scoring`, `ticket_result`, `method_draw_figure`

In plain words:

- `forecast`: a variant's prediction for a draw, or the record that it made none.
- `forecast_number`: the score and the place the variant gave every number.
- `ticket_number`: the predicted numbers of its TOP prediction (the numbers it ranks highest) and of its WORST
  prediction (those it ranks lowest). A ticket is a prediction, never the numbers drawn.
- `scoring`: that the prediction was compared with the draw's official results.
- `ticket_result`: how each of the two predictions did: its matches and its division.

```mermaid
erDiagram
    draw ||--o{ forecast : "R08<br/>drw_number = fct_drw_number"
    variant ||--o{ forecast : "R09<br/>var_identity = fct_var_identity"
    barrel ||--o{ forecast_number : "R10<br/>bar_id = fnm_bar_id"
    forecast ||--o{ forecast_number : "R11<br/>fct_drw_number = fnm_drw_number<br/>fct_var_identity = fnm_var_identity"
    forecast_number ||..o{ ticket_number : "R12<br/>fnm_drw_number = tkn_drw_number<br/>fnm_var_identity = tkn_var_identity<br/>fnm_bar_id = tkn_bar_id<br/>fnm_number = tkn_number"
    forecast ||--o| scoring : "R13<br/>fct_drw_number = scg_drw_number<br/>fct_var_identity = scg_var_identity"
    scoring ||--o{ ticket_result : "R14<br/>scg_drw_number = tkr_drw_number<br/>scg_var_identity = tkr_var_identity"
    barrel ||--o{ method_draw_figure : "R15<br/>bar_id = mdf_bar_id"
    scoring ||--o{ method_draw_figure : "R16<br/>scg_drw_number = mdf_drw_number<br/>scg_var_identity = mdf_var_identity"
    forecast {
        INTEGER fct_drw_number PK, FK
        TEXT fct_var_identity PK, FK
    }
    forecast_number {
        INTEGER fnm_drw_number PK, FK, UK
        TEXT fnm_var_identity PK, FK, UK
        TEXT fnm_bar_id PK, FK, UK
        INTEGER fnm_number PK "any number of the barrel"
        INTEGER fnm_frozen_place UK "1 is its best"
    }
    ticket_number {
        INTEGER tkn_drw_number PK, FK, UK
        TEXT tkn_var_identity PK, FK, UK
        TEXT tkn_bar_id PK, FK, UK
        TEXT tkn_type PK, UK "TOP or WORST prediction"
        INTEGER tkn_position PK
        INTEGER tkn_number FK, UK "a predicted number"
    }
    scoring {
        INTEGER scg_drw_number PK, FK
        TEXT scg_var_identity PK, FK
    }
    ticket_result {
        INTEGER tkr_drw_number PK, FK
        TEXT tkr_var_identity PK, FK
        TEXT tkr_type PK "TOP or WORST prediction"
    }
    method_draw_figure {
        INTEGER mdf_drw_number PK, FK
        TEXT mdf_var_identity PK, FK
        TEXT mdf_bar_id PK, FK
    }
```

**R08. `draw` to `forecast`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `drw_number` = `fct_drw_number`
- The build makes sure of: none before any variant is due.

**R09. `variant` to `forecast`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `var_identity` = `fct_var_identity`
- The build makes sure of: exactly one for every draw from its first target through N + 1; none before.

**R10. `barrel` to `forecast_number`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `bar_id` = `fnm_bar_id`

**R11. `forecast` to `forecast_number`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `fct_drw_number` = `fnm_drw_number`
- `fct_var_identity` = `fnm_var_identity`
- The build makes sure of: every number of every barrel under a FORECAST; none under a NO_FORECAST.

**R12. `forecast_number` to `ticket_number`.** A child has exactly one parent; a parent has any number of children.
Not identifying.

- `fnm_drw_number` = `tkn_drw_number`
- `fnm_var_identity` = `tkn_var_identity`
- `fnm_bar_id` = `tkn_bar_id`
- `fnm_number` = `tkn_number`
- The build makes sure of: a number is in the TOP ticket, in the WORST ticket, or in neither.

**R13. `forecast` to `scoring`.** A child has exactly one parent; a parent has at most one child. Identifying.

- `fct_drw_number` = `scg_drw_number`
- `fct_var_identity` = `scg_var_identity`
- The build makes sure of: exactly one for a FORECAST through N; none for a NO_FORECAST; none at N + 1.

**R14. `scoring` to `ticket_result`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `scg_drw_number` = `tkr_drw_number`
- `scg_var_identity` = `tkr_var_identity`
- The build makes sure of: exactly two: TOP and WORST.

**R15. `barrel` to `method_draw_figure`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `bar_id` = `mdf_bar_id`

**R16. `scoring` to `method_draw_figure`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `scg_drw_number` = `mdf_drw_number`
- `scg_var_identity` = `mdf_var_identity`
- The build makes sure of: exactly one for each barrel of the game.

### E. the ranking reports, as reported through a draw

#### `report_endpoint`, `report_coverage`

In plain words:

- `report_coverage`: whether each ranking report as at a draw was loaded, and why not.

```mermaid
erDiagram
    draw ||--o| report_endpoint : "R17<br/>drw_number = rep_drw_number"
    report_endpoint ||--o{ report_coverage : "R18<br/>rep_drw_number = rcv_drw_number"
    report_endpoint {
        INTEGER rep_drw_number PK, FK "as at this draw"
    }
    report_coverage {
        INTEGER rcv_drw_number PK, FK
        TEXT rcv_kind PK
    }
```

**R17. `draw` to `report_endpoint`.** A child has exactly one parent; a parent has at most one child. Identifying.

- `drw_number` = `rep_drw_number`
- The build makes sure of: exactly one, for every draw of the database.

**R18. `report_endpoint` to `report_coverage`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `rep_drw_number` = `rcv_drw_number`
- The build makes sure of: exactly three: one for each kind of CSV.

#### `track_ranking`, `track_result`

In plain words:

- `track_result`: a track as at a draw. A track is one variant's TOP predictions, or its WORST ones, followed through
  the draws, so a variant has two.

```mermaid
erDiagram
    draw ||--o| track_ranking : "R19<br/>drw_number = trr_drw_number"
    track_ranking ||--o{ track_result : "R20<br/>trr_drw_number = trk_drw_number"
    variant ||--o{ track_result : "R21<br/>var_identity = trk_var_identity"
    track_ranking {
        INTEGER trr_drw_number PK, FK "as at this draw"
    }
    track_result {
        INTEGER trk_drw_number PK, FK "as at this draw"
        TEXT trk_var_identity PK, FK
        TEXT trk_type PK "TOP or WORST predictions"
    }
```

**R19. `draw` to `track_ranking`.** A child has exactly one parent; a parent has at most one child. Identifying.

- `drw_number` = `trr_drw_number`

**R20. `track_ranking` to `track_result`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `trr_drw_number` = `trk_drw_number`
- The build makes sure of: two for each INCLUDED variant due by that draw; none if all were omitted.

**R21. `variant` to `track_result`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `var_identity` = `trk_var_identity`

#### `method_ranking`, `method_result`

In plain words:

- `method_result`: one variant as a whole, as at a draw: its ranking, its TOP prediction and its WORST.

```mermaid
erDiagram
    draw ||--o| method_ranking : "R22<br/>drw_number = mtr_drw_number"
    method_ranking ||--o{ method_result : "R23<br/>mtr_drw_number = mth_drw_number"
    variant ||--o{ method_result : "R24<br/>var_identity = mth_var_identity"
    method_ranking {
        INTEGER mtr_drw_number PK, FK "as at this draw"
    }
    method_result {
        INTEGER mth_drw_number PK, FK "as at this draw"
        TEXT mth_var_identity PK, FK
    }
```

**R22. `draw` to `method_ranking`.** A child has exactly one parent; a parent has at most one child. Identifying.

- `drw_number` = `mtr_drw_number`

**R23. `method_ranking` to `method_result`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `mtr_drw_number` = `mth_drw_number`
- The build makes sure of: one for each included variant due by that draw; none if all were omitted.

**R24. `variant` to `method_result`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `var_identity` = `mth_var_identity`

#### `hit_rate`

In plain words:

- `hit_rate`: how often a track had each kind of success, as at a draw.

```mermaid
erDiagram
    draw ||--o{ hit_rate : "R25<br/>drw_number = hit_drw_number"
    variant ||--o{ hit_rate : "R26<br/>var_identity = hit_var_identity"
    event ||--o{ hit_rate : "R27<br/>evt_id = hit_evt_id"
    hit_rate {
        INTEGER hit_drw_number PK, FK "as at this draw"
        TEXT hit_var_identity PK, FK
        TEXT hit_type PK "TOP or WORST predictions"
        TEXT hit_evt_id PK, FK
    }
```

**R25. `draw` to `hit_rate`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `drw_number` = `hit_drw_number`

**R26. `variant` to `hit_rate`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `var_identity` = `hit_var_identity`

**R27. `event` to `hit_rate`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `evt_id` = `hit_evt_id`
- The build makes sure of: every event of the game for each track in a loaded hit-rate CSV.

#### `report_inventory`, `report_setting`

```mermaid
erDiagram
    report_inventory {
        INTEGER rin_id PK
    }
    report_setting {
        TEXT rst_name PK
    }
```

### F. the two OV-1 series, whole and exact

#### `ov1_series`, `ov1_lambda`, `ov1_line`, `ov1_log`, `ov1_weight`, `ov1_member`, `ov1_computed_in`

```mermaid
erDiagram
    ov1_series ||--o{ ov1_lambda : "R28<br/>ovs_id = ovd_ovs_id"
    ov1_series ||--o{ ov1_line : "R29<br/>ovs_id = ovl_ovs_id"
    draw ||--o{ ov1_line : "R30<br/>drw_number = ovl_drw_number"
    ov1_line ||--o{ ov1_log : "R31<br/>ovl_ovs_id = ovg_ovs_id<br/>ovl_drw_number = ovg_drw_number"
    ov1_lambda ||--o{ ov1_log : "R32<br/>ovd_ovs_id = ovg_ovs_id<br/>ovd_index = ovg_ovd_index"
    ov1_line ||--o{ ov1_weight : "R33<br/>ovl_ovs_id = ovw_ovs_id<br/>ovl_drw_number = ovw_drw_number"
    ov1_line ||--o{ ov1_member : "R34<br/>ovl_ovs_id = ovm_ovs_id<br/>ovl_drw_number = ovm_drw_number"
    ov1_line ||--o{ ov1_computed_in : "R35<br/>ovl_ovs_id = ovc_ovs_id<br/>ovl_drw_number = ovc_drw_number"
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

**R28. `ov1_series` to `ov1_lambda`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `ovs_id` = `ovd_ovs_id`
- The build makes sure of: exactly six.

**R29. `ov1_series` to `ov1_line`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `ovs_id` = `ovl_ovs_id`
- The build makes sure of: every line of the file; none where the file is a header alone.

**R30. `draw` to `ov1_line`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `drw_number` = `ovl_drw_number`

**R31. `ov1_line` to `ov1_log`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `ovl_ovs_id` = `ovg_ovs_id`
- `ovl_drw_number` = `ovg_drw_number`
- The build makes sure of: exactly six, on a line whose factor is one as on any other.

**R32. `ov1_lambda` to `ov1_log`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `ovd_ovs_id` = `ovg_ovs_id`
- `ovd_index` = `ovg_ovd_index`
- The build makes sure of: one for each line of the series.

**R33. `ov1_line` to `ov1_weight`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `ovl_ovs_id` = `ovw_ovs_id`
- `ovl_drw_number` = `ovw_drw_number`
- The build makes sure of: exactly one for each number of the main barrel.

**R34. `ov1_line` to `ov1_member`.** A child has exactly one parent; a parent has any number of children. Identifying.

- `ovl_ovs_id` = `ovm_ovs_id`
- `ovl_drw_number` = `ovm_drw_number`
- The build makes sure of: the cohort as stored.

**R35. `ov1_line` to `ov1_computed_in`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `ovl_ovs_id` = `ovc_ovs_id`
- `ovl_drw_number` = `ovc_drw_number`
- The build makes sure of: the audit's roles as stored.

### G. tracing, and the dictionary

#### `source_file`

```mermaid
erDiagram
    variant |o..o{ source_file : "R36<br/>var_identity = sfl_var_identity"
    draw |o..o{ source_file : "R37<br/>drw_number = sfl_drw_number"
    source_file {
        TEXT sfl_path PK
        TEXT sfl_var_identity FK
        INTEGER sfl_drw_number FK
    }
```

**R36. `variant` to `source_file`.** A child has no parent or one; a parent has any number of children. Not
identifying.

- `var_identity` = `sfl_var_identity`

**R37. `draw` to `source_file`.** A child has no parent or one; a parent has any number of children. Not identifying.

- `drw_number` = `sfl_drw_number`

#### `supplied_object`, `dictionary`

```mermaid
erDiagram
    supplied_object ||--o{ dictionary : "R38<br/>sob_name = dic_table"
    supplied_object {
        TEXT sob_name PK
    }
    dictionary {
        TEXT dic_table PK, FK, UK
        TEXT dic_field PK
        INTEGER dic_position UK
    }
```

**R38. `supplied_object` to `dictionary`.** A child has exactly one parent; a parent has any number of children.
Identifying.

- `sob_name` = `dic_table`
- The build makes sure of: every field of every supplied table and view, and no other.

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
- `drawn_number`: primary key (dnm_drw_number, dnm_role, dnm_drawn_order); also unique: (dnm_drw_number, dnm_bar_id,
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
- `supplied_object`: primary key (sob_name).
- `dictionary`: primary key (dic_table, dic_field); also unique: (dic_table, dic_position).

## 5. Joins that are real and not enforced

- `forecast, scoring` to `results_version`, on the results version and its SHA-256, together. Not enforced: a repaired
  ledger can lack an old version; the gap is shown (v_results_version_unmatched), never invented.
- `ov1_member` to `variant`, on ovm_variant_identity = var_identity. Not enforced: an old cohort can name a variant
  since retired, which has no row here.
- `ticket_result` to `track_result`, on draw, variant and type. Not enforced: a draw's own result beside the report
  through that draw: related, neither the other's parent.
- `ticket_result` to `division`, on tkr_division = dvn_number. Not enforced: 0 means scored and no prize, and is no
  division.
- `track_result, method_result` to `measure, sort`, on the measure's or the sort's name inside the field's own name.
  Not enforced: it is a name and not a value; the tall views make it a value.
- `hit_rate` to `report_coverage`, on hit_drw_number = rcv_drw_number, with rcv_kind HIT_RATES. Not enforced: the kind
  is a constant of the table, not a field of it.
- `variant_game` to `game`, on vgm_game = gam_id. Not enforced: the other game has no row in this game's database.
- `build` to `results_version`, on bld_rsv_version = rsv_version. Not enforced: the build itself makes sure of it.
- `report_inventory` to `draw`, on rin_reported_to_drw_number = drw_number. Not enforced: an inventory can name a draw
  this database does not hold; it is stored as found.
- `v_track_measure, v_method_measure` to `measure`, on the view's mea_id = mea_id. Not enforced: a view has no
  enforced key.
- `v_track_rank, v_method_rank` to `sort`, on the view's srt_id = srt_id. Not enforced: a view has no enforced key.

## 6. The supplied views: what each reads, its own key, and how its rows are made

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
    forecast_number --> v_forecast_number_rank
    ticket_result --> v_track_division_running
    division --> v_track_division_running
    ticket_result --> v_track_running
    barrel --> v_track_running
    track_result --> v_track_measure
    track_result --> v_track_rank
    method_result --> v_method_measure
    method_result --> v_method_rank
    v_track_measure --> v_at_a_glance_counts
    measure --> v_at_a_glance_counts
    ov1_line --> v_ov1_line_numeric
    game --> v_fair_one_in
    division --> v_fair_one_in
    main_hit_chance --> v_fair_one_in
    event --> v_fair_one_in
    forecast --> v_results_version_unmatched
    scoring --> v_results_version_unmatched
    results_version --> v_results_version_unmatched
    dictionary --> v_dictionary_report
    supplied_object --> v_dictionary_report
```

- `v_draw_wide`: a draw record on one row, with its official as-drawn numbers. **Its own key:** vdw_drw_number.
  **Reads:** draw, drawn_number. **Rows:** every draw, a pending one too, with its numbers gathered onto the one row.
- `v_draw_sorted`: a drawn main number, in rising order, as a score line has them. **Its own key:** vds_drw_number,
  vds_sorted_place. **Reads:** drawn_number. **Rows:** the main numbers only, numbered in rising order within a draw.
- `v_target_coverage`: every variant at every draw: forecast, score and state, holes too. **Its own key:**
  vtc_drw_number, vtc_var_identity. **Reads:** variant, draw, forecast, scoring. **Rows:** EVERY pair of an included
  variant and a draw, with its forecast and its scoring joined on where they exist; nothing is left out, so the rows
  are the variants times the draws.
- `v_forecast_number_hit`: every number of every FORECAST, and whether it was drawn. **Its own key:** vfh_drw_number,
  vfh_var_identity, vfh_bar_id, vfh_number. **Reads:** forecast_number, draw, drawn_number. **Rows:** every number of
  every FORECAST, with the drawn numbers joined on twice (as a number of its own barrel; as a supplementary); neither
  join can match more than one row.
- `v_ticket_number_hit`: a predicted number of a TOP or WORST ticket, in order, and its hit. **Its own key:**
  vth_drw_number, vth_var_identity, vth_bar_id, vth_type, vth_position. **Reads:** ticket_number,
  v_forecast_number_hit. **Rows:** every number of every ticket, in its order.
- `v_forecast_number_rank`: a number of a FORECAST with its mid-rank among tied scores. **Its own key:**
  vfr_drw_number, vfr_var_identity, vfr_bar_id, vfr_number. **Reads:** forecast_number. **Rows:** every number of
  every FORECAST, ranked within its forecast and barrel.
- `v_track_division_running`: a track (TOPs, WORSTs) at a scored draw, by division: wins SO FAR. **Its own key:**
  vdr_var_identity, vdr_type, vdr_drw_number, vdr_dvn_number. **Reads:** ticket_result, division. **Rows:** every
  scored ticket with every division of the game, counted in draw order within the track: each row counts that draw and
  earlier ones, never later. The scored tickets are multiplied by the divisions.
- `v_track_running`: a track (TOPs or WORSTs) at a scored draw: hits so far, less luck. **Its own key:**
  vtr_var_identity, vtr_type, vtr_drw_number. **Reads:** ticket_result, barrel. **Rows:** every scored ticket, added
  up in draw order within its track.
- `v_track_measure`: a track (TOPs or WORSTs), a draw and a measure: tall values. **Its own key:** vtm_drw_number,
  vtm_var_identity, vtm_type, vtm_mea_id. **Reads:** track_result. **Rows:** the rows of the wide table times the
  tested measures.
- `v_track_rank`: a track (TOPs, WORSTs), a draw and a SORT: reported rank and tags. **Its own key:** vtk_drw_number,
  vtk_var_identity, vtk_type, vtk_srt_id. **Reads:** track_result. **Rows:** the rows of the wide table times the
  SORTS: a measure with three sorts gives three rows, which is why ranks are kept out of v_track_measure.
- `v_method_measure`: a whole method (TOP and WORST), a draw and a measure: tall values. **Its own key:**
  vmm_drw_number, vmm_var_identity, vmm_mea_id. **Reads:** method_result. **Rows:** the rows of the wide table times
  the measures of a whole method.
- `v_method_rank`: one variant as a whole, a draw, a SORT: its reported rank and tags. **Its own key:**
  vmk_drw_number, vmk_var_identity, vmk_srt_id. **Reads:** method_result. **Rows:** the rows of the wide table times
  the sorts of a whole method.
- `v_at_a_glance_counts`: a track as at a draw: counts of tests with Z at +2 or -2 or beyond. **Its own key:**
  vag_drw_number, vag_var_identity, vag_type. **Reads:** v_track_measure, measure. **Rows:** the tall view's rows of
  TESTED measures, gathered to one row a track and draw.
- `v_ov1_line_numeric`: a draw of a series, with its exact texts read as numbers. **Its own key:** von_ovs_id,
  von_drw_number. **Reads:** ov1_line. **Rows:** every line of both series.
- `v_fair_one_in`: a fair chance of this game, as "one in" odds. **Its own key:** vfo_what, vfo_key. **Reads:** game,
  division, main_hit_chance, event. **Rows:** the four tables' fair chances, one after another.
- `v_results_version_unmatched`: a forecast or score whose results version has no ledger line. **Its own key:**
  vru_record, vru_drw_number, vru_var_identity. **Reads:** forecast, scoring, results_version. **Rows:** the forecasts
  and the scores whose version and digest have no ledger line; normally no row at all.
- `v_dictionary_report`: the field report as a query: a field, with its table's own words. **Its own key:** vdc_table,
  vdc_field. **Reads:** dictionary, supplied_object. **Rows:** every row of the dictionary, with its table's own words
  joined on.

## 7. Where the model repeats or combines on purpose

The model starts from third normal form: each fact once, in the table whose key it depends on. These are the places
where it repeats or combines on purpose. Most depart from that form; not all: a frozen place, for one, does not follow
from tied scores.

- `drw_has_drawn_results`: follows from the last accepted draw. Why: the owner asked for a real field. The authority:
  the accepted results; the build fails on any difference.
- `trk_MR7_MAIN_Z_low`, `trk_MR7_MAIN_excess_sigma_low`: in the two wide tables, the sigmas and Z of every exact
  measure follow from its logarithms. Why: they are the reports' own values. The authority: the CSV, each cell loaded
  as written and none recalculated.
- `mdf_mean_mid_rank`, `mdf_mean_frozen_place`: follow from the totals beside them. Why: they are the figures the
  workbook shows. The authority: the totals; the build checks each mean against its own.
- `gam_fair_any_prize_FRACTION`, `bar_fair_top_wins_FRACTION`: the exact text p/q beside its number, for every
  _FRACTION field. Why: exactness kept, and a number to compute with. The authority: the text; the build makes the
  number from it.
- `trk_tags`, `trk_missing_reasons`, `mth_tags`: several words in one cell, as in every tags field. Why: kept as
  reported; splitting them would be a new reading. The authority: the CSV.
- `var_family`, `var_name`: the two parts of var_identity. Why: to select by family. The authority: the identity; a
  rule of the table holds the three together.
- `fnm_frozen_place`: the stored order beside the score, from which it does not follow where scores are tied. Why:
  tied scores are ordered once and frozen. The authority: the forecast's own line; the build checks that the places
  run from 1 to the barrel's size.
- `dnm_is_supplementary`, `dnm_is_powerball`, `dnm_bar_id`: follow from dnm_role. Why: flags the owner asked for, and
  a joining field. The authority: the role; rules of the table hold them to it.
- `hit_k_3_is_attainable`: follows from the cells after it. Why: tells two different empties apart. The authority: the
  file's cells; rules of the table and the build hold them together.
- `hit_scored`, `hit_grid_tag`, `hit_low_n`: facts of a track, repeated on each of its events. Why: the CSV has them
  so. The authority: the CSV; the build checks that they are the same on every event of a track at a draw.
