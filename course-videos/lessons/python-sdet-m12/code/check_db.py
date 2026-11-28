import sqlite3
from pathlib import Path

# Point this at your TestMarket Lab clone's database file.
DB_PATH = Path("/home/user/testmarket-lab/data/testmarket.db")

con = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
con.row_factory = sqlite3.Row

row = con.execute(
    "SELECT id, name, stock FROM products WHERE slug = ?",
    ("wireless-mouse",),
).fetchone()
# -> 1 Wireless Mouse 50  (on a freshly seeded DB)
print(row["id"], row["name"], row["stock"])

con.close()
