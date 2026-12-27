# Using SQLite mathematical functions in views and research queries

27 December 2026, Adelaide · ChatGPT independent reviewer · Reference for the owner and Claude

Raised by the owner during the AV build. This document records the owner's Windows evidence, a proposed three-level approach to mathematical functions, and recommendations for AV, AV-EDGE and future database research. It grants no additional authority to change software, run a study, install or release anything.

**Recommendation.** Use native SQLite mathematics in permanent views when the supported programs can evaluate those views and the calculation is clear, accurate and reasonably efficient. Reserve Python extensions for analyses that need them. Keep the underlying observations and the decisions that produced a forecast inspectable.

## 1. Native Windows evidence from the owner

The owner ran the following commands from `a_p_r_i_r_DEV\DB` on the 3900X. Both created and queried an in-memory view. No project database was needed.

**Project virtual environment**

```bat
..\.venv\Scripts\python.exe -I -B -c "import sqlite3; c=sqlite3.connect(':memory:'); print(sqlite3.sqlite_version); c.execute('CREATE VIEW test_math AS SELECT sqrt(25), exp(1), ln(10), power(2,3), degrees(atan2(1,1))'); print(c.execute('SELECT * FROM test_math').fetchall())"
```

```text
3.53.4
[(5.0, 2.718281828459045, 2.302585092994046, 8.0, 45.0)]
```

**Project SQLite shell**

```bat
system\tools\sqlite3.exe -batch -bail :memory: "SELECT sqlite_version(); CREATE VIEW test_math AS SELECT sqrt(25), exp(1), ln(10), power(2,3), degrees(atan2(1,1)); SELECT * FROM test_math;"
```

```text
3.55.0
5.0|2.7182818284590451|2.3025850929940459|8.0|45.0
```

**Both passed for the expressions shown.** The displayed precision differs. These results establish support for those functions in views on those two executables. They do not establish byte-identical floating-point output, support for every extension, or compatibility with every SQLite reader.

An earlier owner test using `py` reported SQLite 3.53.4, `ENABLE_MATH_FUNCTIONS` enabled and a list of registered scalar functions. The two project tests above are the stronger evidence for the project. They are the owner's results. The reviewer did not independently execute the Windows commands. Confirmation on the i5 remains outstanding at the time of this note.

## 2. What this means for permanent views

SQLite stores the SQL definition of a view. The connection reading it needs the functions used by the query. A successful CREATE VIEW alone is insufficient evidence. Read a row that actually evaluates each expression.

| Route | Where the SQL executes | Practical consequence |
|---|---|---|
| `DB_QUERY.bat` | Project Python's SQLite through the session helper | Native functions of that build, plus functions explicitly registered on that connection |
| `DB_PYTHON.bat` | Project Python running the supplied script | The script must use the configured connection or register any required extensions itself |
| `DB_OPEN.bat` | Supplied `system\tools\sqlite3.exe` after the Python opening check | The separate shell does not inherit Python function registrations |
| External database application | Its own SQLite implementation and extensions | Check its capabilities before relying on a view |

A derived quantity in a view can simplify tables, avoid redundant stored columns, expose the mathematics and let the owner ask new questions without rebuilding the database. The [AV trial schema](CLAUDE_WEB_TOOLS/average_vectors/trial_schema.sql) already uses `sqrt()` for the distance from an adjusted goal to its assigned position.

Keep stored calculations where recalculation is costly, precision matters to a decision, or a later reader must know exactly which value determined an outcome.

## 3. Proposed three levels of mathematical capability

| Level | Capability | Recommended use |
|---|---|---|
| 1 | Standard arithmetic, comparisons, CASE, aggregates, window functions and recursive queries | Use freely within supported SQLite versions |
| 2 | SQLite's extended built-in mathematical functions | Use in supplied permanent views and queries after checking the functions required by the supported readers |
| 3 | Optional Python, NumPy and SciPy functions registered on a connection | Initially use for analytical queries and temporary views through Python |

### Level 2. Native mathematics

Examples include `sqrt`, `power`, `exp`, `ln`, `log`, `log2`, `sin`, `cos`, `atan2`, `degrees`, `radians`, `floor`, `ceil`, `mod` and `pi`. SQLite provides these when built with the mathematical functions option. No Python registration is needed in such a build.

### Level 3. Optional research extensions

A future shared module, perhaps `DB\system\db_math.py`, could register selected functions on a Python connection using `create_function()`, `create_aggregate()` and, where appropriate, `create_window_function()`.

The implementation lives on each connection. Saving the database does not save the Python code. A permanent view referring to a Python function could work through one configured session and fail in the supplied shell. A temporary view confines the dependency to the connection on which it was registered.

Start with actual enquiries that native SQL cannot conveniently answer. Keep the core permanent views accessible through the supplied shell. No new library of functions is needed to proceed with AV.

## 4. Points for Claude

1. Assess the three-level approach against the existing project rules and identify any concrete compatibility constraints.
2. Consider native functions where they simplify AV views, aid inspection or reduce storage. Preserve the meaning of the approved calculation.
3. Retain the owner's Windows evidence in the project record.
4. Record Level 3 as a possible database enhancement for consideration **after AV and AV-EDGE**, when the owner has practical examples to assess. This is a proposed review point, not an implementation commitment.

The AV build need not pause or expand substantially for this reference.

## Appendix A. Reviewer's recommendations

### A1. Check the capabilities that are actually used

Include small tests for the expressions required by supplied views in the project's Python SQLite and supplied shell. Use the owner's tests above as a starting point. Confirm on the i5 at its next relevant authorised Windows check.

For an inventory, the following queries are useful.

```sql
SELECT sqlite_version() AS sqlite_version,
       sqlite_compileoption_used('ENABLE_MATH_FUNCTIONS') AS math_enabled;

SELECT name, narg, builtin
FROM pragma_function_list
WHERE type = 's'
ORDER BY name, narg;
```

The inventory supplements the execution test. Different SQLite versions can meet the same requirements. Document those requirements for external readers.

### A2. Possible applications to AV and AV-EDGE

- Spatial displacement, length of the averaged three-dimensional vector and direction of travel.
- Direction changes between arrows, changes in spatial speed, straightness and curvature.
- Distance to the nearest physical boundary or corner, distance past a boundary and changes due to edge handling.
- Distance from an adjusted projection to its assigned position, including changes due to collision resolution.
- Spatial concentration and density.

These are analytical possibilities. They add no forecasting variants, scores or primary statistical tests.

**Illustrative SQL using the trial schema.** The temporary view lasts for this session. Check field names against the applicable AV definition before reuse.

```sql
CREATE TEMP VIEW v_vector_properties AS
SELECT
    cmb_key,
    lnd_target,
    lnd_number,
    average_across,
    average_down,
    sqrt(
        average_across * average_across +
        average_down * average_down
    ) AS spatial_distance,
    sqrt(
        average_across * average_across +
        average_down * average_down + 1.0
    ) AS vector_length_3d,
    CASE
        WHEN average_across = 0 AND average_down = 0 THEN NULL
        ELSE degrees(atan2(average_down, average_across))
    END AS direction_degrees
FROM v_landing;

SELECT *
FROM v_vector_properties
ORDER BY cmb_key, lnd_target, lnd_number
LIMIT 7;
```

One row describes the **averaged** step from one current position. The spatial distance is the length of that step's spatial component. It does not measure the distance covered along the entire historical path. The forward component is exactly one draw. Positive rows extend downwards, so zero degrees points right and positive 90 degrees points down. In AV-A the shared displacement occurs on seven rows. Count it once when analysing collective motion.

### A3. Mathematical and numerical care

- SQLite's `ln(x)` is natural logarithm, `log(x)` is base 10 and `log2(x)` is base 2.
- A stationary spatial vector has undefined spatial direction and three-dimensional length one in the chosen units.
- Use floating-point division deliberately. Handle NULL, domain errors and zero denominators explicitly. Many native mathematical functions return NULL for invalid domains. An aggregate ignoring NULL could silently change the sample size.
- Use stable formulae for extreme values and avoid rounding before comparison. Identical mathematical expressions can have different floating-point representations.
- Distinguish coordinate changes across a wrap seam from physical distances. Define the geometry used in each enquiry. Handle one-dimensional layouts and padding explicitly.
- Preserve the exact inputs, accepted tie rules and recorded decisions for forecasts, assignment, WORST and scoring. An approximate derived value displayed by a view must not silently replace the value used to make a decision.

### A4. Possible Level 3 functions

| Area | Candidates to consider when needed |
|---|---|
| Descriptive statistics | Population and sample variance and standard deviation, skewness, kurtosis, median, quantiles, median absolute deviation, covariance and correlation |
| Distributions | Normal CDF, survival function and inverse CDF, binomial and hypergeometric mass and tail functions, chi-square survival function |
| Special functions | Combinations, logarithms of combinations, error function and complementary error function |
| Information and sequence analysis | Shannon entropy, mutual information, autocorrelation, regression slope and intercept |

Specify definitions, parameter conventions, minimum samples, ordering and treatment of missing values. Draw number is the sole scientific time axis. For sequence calculations supply the order explicitly. Keep games separate.

### A5. Statistical validity

The owner's example from Google illustrates useful registration mechanisms. Its example lottery analysis needs changes for this project.

- Sampling integers independently allows duplicate mains within a draw. Fair histories require seven distinct mains, sampled without replacement within each draw.
- Counting only observed categories drops legitimate zero-frequency labels. Include the full legal label range.
- The ordinary Pearson multinomial reference assumes independent categorical observations. The seven indicators within one draw are dependent. Preserve the actual drawing mechanism in the reference calculation or fair-history simulation.
- Entropy describes a distribution. A frequency estimate alone cannot establish predictive usefulness.

A general-purpose SQL function does not choose the scientific null model. Document the assumptions and interpretation of each supplied statistical calculation.

### A6. Implementation and performance

Prefer native SQLite functions where available. For Python extensions:

- Register the required functions on each intended connection. Mark a scalar deterministic only when that promise holds.
- Convert results to supported SQLite types. Handle invalid input, overflow, NULL and non-finite results deliberately.
- Use stable streaming aggregates where feasible. A Python list of an entire group can be expensive.
- Measure representative invented workloads before adopting a callback for millions of rows. Compare with vectorised calculations outside SQL. Aggregates still invoke a Python step for each row.
- Avoid exposing unsafe application functions through schema objects. Preserve connection security settings.
- When results are expensive or scientifically important, consider storing the values with their inputs, version and provenance.

### A7. Design principle

Keep each database portable, understandable and useful for ordinary SQL. Retain observations, essential intermediate calculations and scientific decisions. Derive further quantities through views where that makes investigation simpler, accurate and efficient. Leave room for questions the owner and reviewers have yet to think of.

## Official references

- [SQLite mathematical functions](https://www.sqlite.org/lang_mathfunc.html)
- [SQLite CREATE VIEW](https://www.sqlite.org/lang_createview.html)
- [SQLite application-defined functions](https://www.sqlite.org/appfunc.html)
- [Python sqlite3 connection API](https://docs.python.org/3/library/sqlite3.html)
- [SciPy Pearson chi-square test and assumptions](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chisquare.html)
