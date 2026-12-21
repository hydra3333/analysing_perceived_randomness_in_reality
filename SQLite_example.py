# EXAMPLE-only to create a table with one of everything fields.
import sqlite3

# Connect to an in-memory database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Explicitly set database text encoding to UTF-8 (must be done before creating tables)
cursor.execute('PRAGMA encoding = "UTF-8";')

# Create a STRICT table.
# Note: Only INT, INTEGER, REAL, TEXT, BLOB, and ANY are valid type keywords here.
schema = """
CREATE TABLE strict_types_demo (
    -- 1. INTEGER (64-bit signed primary key)
    id INTEGER PRIMARY KEY,

    -- 2. INT Unsigned 8-bit (0 to 255)
    uint8_val INT NOT NULL
        CONSTRAINT chk_strict_types_demo_uint8_bounds CHECK (uint8_val >= 0 AND uint8_val <= 255),

    -- 3. INT Signed 8-bit (-128 to 127)
    int8_val INT NOT NULL
        CONSTRAINT chk_strict_types_demo_int8_bounds CHECK (int8_val >= -128 AND int8_val <= 127),

    -- 4. INT Unsigned 16-bit (0 to 65,535)
    uint16_val INT NOT NULL
        CONSTRAINT chk_strict_types_demo_uint16_bounds CHECK (uint16_val >= 0 AND uint16_val <= 65535),

    -- 5. INT Signed 16-bit (-32,768 to 32,767)
    int16_val INT NOT NULL
        CONSTRAINT chk_strict_types_demo_int16_bounds CHECK (int16_val >= -32768 AND int16_val <= 32767),

    -- 6. INT Unsigned 32-bit (0 to 4,294,967,295)
    uint32_val INT NOT NULL
        CONSTRAINT chk_strict_types_demo_uint32_bounds CHECK (uint32_val >= 0 AND uint32_val <= 4294967295),

    -- 7. INT Signed 32-bit (-2,147,483,648 to 2,147,483,647)
    int32_val INT NOT NULL
        CONSTRAINT chk_strict_types_demo_int32_bounds CHECK (int32_val >= -2147483648 AND int32_val <= 2147483647),

    --    INTEGER Unsigned 64-bit does not exist natively
    -- 8. INTEGER Signed 64-bit (SQLite's native integer ceiling)
    int64_val INTEGER NOT NULL
        CONSTRAINT chk_strict_types_demo_int64_bounds CHECK (int64_val >= -9223372036854775808 AND int64_val <= 9223372036854775807),

    -- 9. REAL (64-bit IEEE 754 float, unconstrained)
    float64_val REAL NOT NULL,

    -- 10. REAL (64-bit IEEE 754 float, constrained to positive/zero numbers)
    float64_positive_val REAL NOT NULL
        CONSTRAINT chk_strict_types_demo_float64_non_negative CHECK (float64_positive_val >= 0.0),

    -- 11. REAL (64-bit IEEE 754 float, constrained to negative/zero numbers)
    float64_negative_val REAL NOT NULL
        CONSTRAINT chk_strict_types_demo_float64_non_positive CHECK (float64_negative_val <= 0.0),

    -- 12. TEXT (Full UTF-8 string, max 50 characters)
    utf8_text TEXT NOT NULL
        CONSTRAINT chk_strict_types_demo_utf8_max_length CHECK (length(utf8_text) <= 50),

    -- 13. TEXT constrained to printable ASCII characters (0x20 space to 0x7E tilde)
    ascii_text TEXT NOT NULL
        CONSTRAINT chk_strict_types_demo_ascii_printable_only CHECK (ascii_text NOT GLOB '*[^ -~]*'),

    -- 14. BLOB (Raw binary data, simulated Unsigned 64-bit integer packed as 8 bytes)
    uint64_blob BLOB NOT NULL
        CONSTRAINT chk_strict_types_demo_uint64_blob_8_bytes CHECK (length(uint64_blob) = 8),

    -- 15. ANY (Accepts any data type without conversion or rejection)
    flexible_any ANY
) STRICT;
"""

cursor.execute(schema)
print("STRICT table created successfully.\n")

# --- TEST 1: Insert a valid row ---
max_uint64 = 18_446_744_073_709_551_615
packed_uint64 = max_uint64.to_bytes(8, byteorder="little", signed=False)

valid_row = (
    255,                    # uint8_val
    -128,                   # int8_val
    65535,                  # uint16_val
    -32768,                 # int16_val
    4294967295,             # uint32_val
    -2147483648,            # int32_val
    9223372036854775807,    # int64_val
    3.141592653589793,      # float64_val
    99.95,                  # float64_positive_val
    -42.5,                  # float64_negative_val
    "Hello 🌍 UTF-8!",      # utf8_text
    "Plain ASCII 123!",     # ascii_text
    packed_uint64,          # uint64_blob
    "Can hold anything"     # flexible_any
)

cursor.execute("""
    INSERT INTO strict_types_demo (
        uint8_val, int8_val, uint16_val, int16_val, uint32_val, int32_val,
        int64_val, float64_val, float64_positive_val, float64_negative_val,
        utf8_text, ascii_text, uint64_blob, flexible_any
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", valid_row)
print("Valid row inserted successfully.")

# Retrieve the row and unpack the unsigned 64-bit integer to verify
cursor.execute("SELECT id, utf8_text, ascii_text, uint64_blob FROM strict_types_demo")
row = cursor.fetchone()
unpacked_uint64 = int.from_bytes(row[3], byteorder="little", signed=False)
print(f"Read back -> ID: {row[0]}, UTF-8: {row[1]}, ASCII: {row[2]}, Unpacked uint64: {unpacked_uint64}\n")

# --- TEST 2: Trigger STRICT and CHECK constraint failures one by one ---
# Format: (description, bad_sql, expected_sqlite_errorname, expected_constraint_name)
test_failures = [
    ("Wrong datatype in INT column",       "UPDATE strict_types_demo SET uint8_val = 'not_a_number'",        "SQLITE_CONSTRAINT_DATATYPE", None),
    ("Unsigned 8-bit underflow (-1)",      "UPDATE strict_types_demo SET uint8_val = -1",                    "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint8_bounds"),
    ("Unsigned 8-bit overflow (256)",      "UPDATE strict_types_demo SET uint8_val = 256",                   "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint8_bounds"),
    ("Signed 8-bit underflow (-129)",      "UPDATE strict_types_demo SET int8_val = -129",                   "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_int8_bounds"),
    ("Signed 8-bit overflow (128)",        "UPDATE strict_types_demo SET int8_val = 128",                    "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_int8_bounds"),
    ("Unsigned 16-bit underflow (-1)",     "UPDATE strict_types_demo SET uint16_val = -1",                   "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint16_bounds"),
    ("Unsigned 16-bit overflow (65536)",   "UPDATE strict_types_demo SET uint16_val = 65536",                "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint16_bounds"),
    ("Signed 16-bit underflow (-32769)",   "UPDATE strict_types_demo SET int16_val = -32769",                "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_int16_bounds"),
    ("Signed 16-bit overflow (32768)",     "UPDATE strict_types_demo SET int16_val = 32768",                 "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_int16_bounds"),
    ("Unsigned 32-bit underflow (-1)",     "UPDATE strict_types_demo SET uint32_val = -1",                   "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint32_bounds"),
    ("Unsigned 32-bit overflow (2^32)",    "UPDATE strict_types_demo SET uint32_val = 4294967296",           "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint32_bounds"),
    ("Signed 32-bit underflow (-2^31-1)",  "UPDATE strict_types_demo SET int32_val = -2147483649",           "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_int32_bounds"),
    ("Signed 32-bit overflow (2^31)",      "UPDATE strict_types_demo SET int32_val = 2147483648",            "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_int32_bounds"),
    ("Signed 64-bit overflow (2^63)",      "UPDATE strict_types_demo SET int64_val = 9223372036854775808",   "SQLITE_CONSTRAINT_DATATYPE", None),
    ("Negative in positive REAL column",   "UPDATE strict_types_demo SET float64_positive_val = -0.01",      "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_float64_non_negative"),
    ("Positive in negative REAL column",   "UPDATE strict_types_demo SET float64_negative_val = 0.01",       "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_float64_non_positive"),
    ("UTF-8 string over 50 chars",         f"UPDATE strict_types_demo SET utf8_text = '{'a' * 51}'",         "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_utf8_max_length"),
    ("Non-ASCII character in ASCII column","UPDATE strict_types_demo SET ascii_text = 'Café'",               "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_ascii_printable_only"),
    ("Wrong byte length in 64-bit BLOB",   "UPDATE strict_types_demo SET uint64_blob = X'01020304'",         "SQLITE_CONSTRAINT_CHECK",    "chk_strict_types_demo_uint64_blob_8_bytes"),
]

for description, bad_sql, expected_errname, expected_constraint in test_failures:
    try:
        cursor.execute(bad_sql)
        raise AssertionError(f"Expected failure did NOT occur for: {description}")
    except sqlite3.IntegrityError as e:
        actual_constraint = (
            str(e).removeprefix("CHECK constraint failed: ")
            if e.sqlite_errorname == "SQLITE_CONSTRAINT_CHECK"
            else None
        )
        assert e.sqlite_errorname == expected_errname, f"Wrong error code: {e.sqlite_errorname}"
        assert actual_constraint == expected_constraint, f"Wrong constraint: {actual_constraint}"
        print(f"[PASS] {description:38} -> {e.sqlite_errorname} ({actual_constraint})")

print("\nAll constraint assertions passed!")
conn.close()
