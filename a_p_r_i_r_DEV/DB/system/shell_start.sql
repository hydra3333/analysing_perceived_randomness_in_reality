-- shell_start.sql (R-052): what the SQLite shell does first when DB_OPEN.bat starts it on a results database.
-- The first two settings are kept by SQLite for a connection only, never in the file, so every session sets them:
-- a row may refer only to a parent that is there, and a trigger may set off a trigger.
PRAGMA foreign_keys = ON;
PRAGMA recursive_triggers = ON;
-- How answers are shown: a boxed table with headings, and a missing value as the word NULL.
.mode box
.headers on
.nullvalue NULL
-- After each statement, how long it took, in seconds (real: by the clock on the wall). The shell writes that line
-- where the answers go, so type .timer off before you send answers to a file with .output or .once.
.timer on
