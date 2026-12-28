import sqlite3

print("")
with sqlite3.connect(":memory:") as conn:
   print("SQLite version:", sqlite3.sqlite_version)
   has_math = conn.execute("SELECT sqlite_compileoption_used('ENABLE_MATH_FUNCTIONS')").fetchone()[0]
   print("Extended math enabled:", bool(has_math))

print("")
MATH_FUNCTIONS = {
    "abs", "acos", "acosh", "asin", "asinh", "atan", "atan2", "atanh",
    "ceil", "ceiling", "cos", "cosh", "degrees", "exp", "floor", "ln",
    "log", "log10", "log2", "max", "min", "mod", "pi", "pow", "power",
    "radians", "random", "round", "sin", "sinh", "sqrt", "tan", "tanh", "trunc"
}
with sqlite3.connect(":memory:") as conn:
    print("SQLite version:", sqlite3.sqlite_version)
    has_math = conn.execute(
        "SELECT sqlite_compileoption_used('ENABLE_MATH_FUNCTIONS')"
    ).fetchone()[0]
    print("Extended math enabled:", bool(has_math))

    # Query all registered scalar functions in SQLite
    rows = conn.execute("""
        SELECT DISTINCT name, narg 
        FROM pragma_function_list 
        WHERE type = 's'
        ORDER BY name, narg
    """).fetchall()

    print("\nAvailable Math Functions:")
    for name, narg in rows:
        if name in MATH_FUNCTIONS:
            args = "variadic" if narg == -1 else f"{narg} arg(s)"
            print(f"  - {name:<10} ({args})")

print("")
