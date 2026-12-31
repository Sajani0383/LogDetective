from pathlib import Path

from db import get_connection

SCHEMA_FILE = Path(__file__).parent / "schema.sql"


def init_db():
    """Create all LogDetective tables from schema.sql."""
    sql = SCHEMA_FILE.read_text()

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()

    print("Tables created (or already existed).")


if __name__ == "__main__":
    init_db()