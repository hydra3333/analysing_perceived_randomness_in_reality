# Clone a Disk db into memory for speedy access

import sqlite3

# 1. Connect to the existing database on disk and a new in-memory database
disk_con = sqlite3.connect("my_database.db")
mem_con = sqlite3.connect(":memory:")

# 2. Clone the entire disk database into RAM
with disk_con:
    disk_con.backup(mem_con)

# 3. Close the disk connection; mem_con now operates completely in RAM
disk_con.close()

# Query or modify the in-memory copy freely
rows = mem_con.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
print("Loaded tables:", rows)

