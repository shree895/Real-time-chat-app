import sqlite3
from pathlib import Path

# Find the database folder
BASE_DIR = Path(__file__).resolve().parent

# Database file
DB_PATH = BASE_DIR / "chatty.db"

# SQL schema file
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_connection():
    """Connect to the Chatty SQLite database."""

    connection = sqlite3.connect(DB_PATH)

    # Return rows in a dictionary-like format
    connection.row_factory = sqlite3.Row

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create database tables using schema.sql."""

    connection = get_connection()

    try:
        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        connection.executescript(schema)
        connection.commit()

        print("Chatty database initialized successfully!")

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()