# The owner's direction on updating the SQLite tools (R-052), relayed with ChatGPT's assessment, 24 December 2026

Kept word for word as the owner gave it to the Claude chat at 18:18 on 24 December 2026 (decision log entry 1428).

---

This blurb is for when you come to consider DB tools: R-052 STAGE 4 - OWNER DIRECTION: SIMPLIFY SQLITE TOOL UPDATES

From the project owner, via ChatGPT, 24 December 2026.

The owner has downloaded the SQLite Windows x64 tools and placed the
two required executables directly in DEV:

a_p_r_i_r_DEV\DB\system\tools\

    sqldiff.exe    3,537,408 bytes
    sqlite3.exe    4,392,960 bytes

The owner's directory listing confirms their presence. No independent
verification of their contents or checksums is claimed here.

The owner questioned the value of maintaining TOOLS_SOURCE.txt,
particularly the inconvenience it introduces when updating SQLite.

ChatGPT has assessed this and recommends removing that requirement.
The owner welcomes the simplification.

Please take the following as a proposed explicit amendment to RAT-193,
paper B section 11, and record it appropriately:

1. Remove the mandatory TOOLS_SOURCE.txt and any dependency on it.
2. Document the official download location and update procedure once
   in the manual and/or DB_README.md.
3. Recommend verification of the downloaded ZIP against SQLite's
   published SHA3-256 checksum, without requiring a retained record.
4. Retain the existing DB approval, fingerprinting, release and
   installation verification arrangements for the two executables.
5. No additional administrative file, registration mechanism or
   approval procedure.

The intended routine update procedure is simply:

- Download the Windows x64 tools ZIP from sqlite.org.
- Verify the download.
- Replace sqlite3.exe and sqldiff.exe in DB\system\tools.
- Make_Installable.bat DB.
- Commit and release through the usual arrangements.

The modest loss of historical download provenance is understood.
The executable files themselves remain subject to Git history and the
project's existing approval and distribution mechanisms.

Please assess whether there is any material reason to retain
TOOLS_SOURCE.txt that ChatGPT has overlooked. Otherwise incorporate
the simplification, including consequential changes to the project
installation list, tests and documentation.

Please also advise the owner when he should commit the two executable
files already placed in DEV, taking account of your concurrent build
commits and avoiding unnecessary Git conflicts.

This is consistent with the owner's standing preference for KISS and
minimal administration. The existing full stage 4 build GO continues.
No operational run, installation or release is authorised by this note.
