import sqlite3
from pathlib import Path

DB_PATH = Path("/home/user/testmarket-lab/data/testmarket.db")
con = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)

con.execute("UPDATE products SET stock = 0 WHERE slug = ?", ("wireless-mouse",))
