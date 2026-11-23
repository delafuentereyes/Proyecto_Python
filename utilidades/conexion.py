import sqlite3
from contextlib import contextmanager
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_DB = RAIZ_PROYECTO / "database.sqlite3"

def obtener_conexion() -> sqlite3.Connection:
    con = sqlite3.connect(RUTA_DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.execute("SELECT 1")
    return con

@contextmanager
def conexion():
    con = obtener_conexion()

    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()
