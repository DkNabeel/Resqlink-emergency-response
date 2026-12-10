import os
import sqlite3
from pathlib import Path

# Vercel's function filesystem is read-only except for /tmp. Set
# RESQLINK_DATABASE_PATH=/tmp/resqlink-emergency.db for temporary smoke tests.
# A managed PostgreSQL database will replace this temporary SQLite storage
# before ResQLink is used as a persistent production service.
DEFAULT_DATABASE_PATH = Path(__file__).resolve().parents[2] / "emergency_response.db"
DATABASE_PATH = Path(
    os.getenv("RESQLINK_DATABASE_PATH", str(DEFAULT_DATABASE_PATH))
).expanduser()


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection
