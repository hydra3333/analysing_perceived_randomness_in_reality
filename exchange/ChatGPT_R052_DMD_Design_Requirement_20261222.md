# R-052-DMD | Predominantly 3NF data model, Crow's Foot ERD and compact field report

Owner direction, 22 December 2026, chat 29. Carry into R-052 stage 3, the model and loader paper.
This elaborates R1, R4 and R5 of position v0.4. The name is a reference within R-052, not a new
ratification number. The requirement applies to supplied database structures and documentation.
The owner's personal research tables, queries and free work area remain unrestricted.

## 1. Design principle

Start with a predominantly third normal form (3NF) relational model. State what one row represents
and identify its candidate keys. Keep the option to denormalise selectively. For a deliberate departure,
briefly record what is repeated or combined, why that helps, which value is authoritative and how the
load or checks keep the representations consistent. No separate exception register is required.

Distinguish the logical relationships from their physical implementation in SQLite. A single diagram
can serve both purposes where clear. Analytical views can provide convenient combinations without
requiring duplication in the underlying tables.

### Worked example only - ranking table and tall view

See [Claude's worked example](Claude_R052_DMD_Companion_Keys_And_Tall_View_20261222.md).
Keep the example in that one place. It illustrates how a stored row can bring several measures
together and how a view can expose one row per measure. In the example, identifying a view row
also requires the measure. This logical identifier is distinct from an enforced table key.
Whether a table satisfies 3NF depends on its keys and functional dependencies, not its width.

The owner clarified on 22 December that the example settles no naming convention, including the
ranking field pattern. Table, view and field names, key composition, the choice of stored and
view forms and their physical implementation remain open for stage 3 and owner agreement.
Carry this distinction forward whenever citing the example.

## 2. Data Model Diagram (DMD) / Entity Relationship Diagram (ERD)

- Use Crow's Foot notation with a small legend. Show the minimum and maximum at both ends of each
  relationship so that zero or one, exactly one, zero or many and one or many are unambiguous.
- Show actual table names, primary keys, foreign keys and all components of composite keys in order.
  Include relevant alternate keys and identify relationships where the parent key forms part of the
  child's primary key.
- Label each link with the corresponding key fields at both ends. For composite links make the
  pairings explicit. Distinguish multiple links to the same table by their roles.
- Identify supplied views distinctly. Show their sources and dependencies on the diagram or a companion
  diagram where clearer. Distinguish logical joins from enforced foreign keys.
- Keep diagrams readable. Put the full field lists in the report. Use an overview and detail diagrams
  if the model warrants them.

## 3. Compact DMD field report

Provide the accompanying field-level data dictionary for every supplied table and view, including
calculated fields. Use close vertical spacing, a compact tabular layout and minimal paragraph gaps.
Aim for one short row per straightforward field. Let longer descriptions wrap where needed.
Avoid squeezing the text into an unreadable font or imposing a uniform description length.

For each table or view give its name, prefix, purpose, what one row means, keys or identifying
columns, relationships and a short example where helpful. For views explain sources, joins,
selection and aggregation, including when a join can multiply counts.

For each field identify the following where applicable, using shared definitions to avoid repetition.

- Exact name, type, key role and component order, referenced field, nullability and default.
- Domain, valid range, units, constraints, and the meaning of zero, NULL or a source placeholder.
- Meaning in plain English, source or derivation, and a reference to the detailed mapping or formula.
- For measures and rankings, explain the comparison population, denominator, direction of benefit,
  time window in draws, ties and bounds wherever these affect interpretation.

Give extra space to esoteric, ambiguous or deceptively familiar fields. For example, explain why
a forecast score differs from an outcome score, why a frozen place can differ from a tied mid-rank,
and why division zero differs from an unscored ticket. These are examples, not schema decisions.
A shared definition may cover a family of measures if each physical field remains easy to find.

## 4. Consistency and timing

Stage 3 presents the proposed model, diagrams, compact report and source mapping together for review.
Reuse the R5 mapping and existing reporting definitions by reference where that avoids duplication.
Stage 4 reconciles them with the implemented versioned SQL, including relevant constraints, unique
indexes and supplied views. Maintain them together when the supplied model changes. Generation from
SQL or shared metadata is an option. No particular tool, separate metadata system or file format is
mandated.

A practical test is whether the owner can follow a composite join from either end, determine the number
of possible matches, interpret a measure and its missing values, and trace it to its source without
having to reverse-engineer the Python or SQL.

## Changes to carry into the next consolidated position

- R1 gains a predominantly 3NF starting point with reasoned selective denormalisation permitted.
- R4 specifies a keyed Crow's Foot diagram and a compact, complete field report with variable detail.
- R5 links field definitions to the source mapping, including derived values and supplied views.
- The stage 3 model paper carries this requirement. No additional stage or approval is introduced.

No coverage choice, detailed schema, build, data access or run is authorised by this note.

END.
