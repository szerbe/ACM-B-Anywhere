import sys
import sqlite3
from pathlib import Path
def open_connection() -> sqlite3.Connection:
    db_path = sys.path[0] + "\\main.db"#the database path, as a string

    if not (Path(db_path).exists()):
        raise FileNotFoundError("Database not found.")#prevent the program from creating a new empty main.db file if it doesn't exist
    return sqlite3.connect(db_path)
