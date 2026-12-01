import sqlite3
import tempfile
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parent / "schema.sql"


def test_database():
    with tempfile.TemporaryDirectory() as temp_dir:
        test_db = Path(temp_dir) / "test_chatty.db"

        connection = sqlite3.connect(test_db)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")

        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        connection.executescript(schema)

        print("1. Database tables created.")

        # Insert two test users
        connection.execute(
            """
            INSERT INTO users (username, chatty_id, password_hash)
            VALUES (?, ?, ?)
            """,
            ("Rahul", "CHAT1001", "test_hash_1")
        )

        connection.execute(
            """
            INSERT INTO users (username, chatty_id, password_hash)
            VALUES (?, ?, ?)
            """,
            ("Aatish", "CHAT1002", "test_hash_2")
        )

        connection.commit()
        print("2. Users inserted successfully.")

        # Insert contact request
        connection.execute(
            """
            INSERT INTO contacts (requester_id, receiver_id, status)
            VALUES (?, ?, ?)
            """,
            (1, 2, "accepted")
        )

        connection.commit()
        print("3. Contact request inserted.")

        # Insert message
        connection.execute(
            """
            INSERT INTO messages (sender_id, receiver_id, content)
            VALUES (?, ?, ?)
            """,
            (1, 2, "Hello Aatish!")
        )

        connection.commit()
        print("4. Message inserted successfully.")

        # Retrieve messages
        messages = connection.execute(
            "SELECT * FROM messages"
        ).fetchall()

        print("\nStored Messages:")

        for message in messages:
            print(dict(message))

        # Test invalid foreign key
        try:
            connection.execute(
                """
                INSERT INTO messages (sender_id, receiver_id, content)
                VALUES (?, ?, ?)
                """,
                (999, 2, "Invalid message")
            )

            connection.commit()
            print("5. Foreign key test FAILED.")

        except sqlite3.IntegrityError:
            connection.rollback()
            print("5. Foreign key test PASSED.")

        # Test duplicate username
        try:
            connection.execute(
                """
                INSERT INTO users (username, chatty_id, password_hash)
                VALUES (?, ?, ?)
                """,
                ("Rahul", "CHAT1003", "test_hash_3")
            )

            connection.commit()
            print("6. Duplicate username test FAILED.")

        except sqlite3.IntegrityError:
            connection.rollback()
            print("6. Duplicate username test PASSED.")

        # Test invalid contact status
        try:
            connection.execute(
                """
                INSERT INTO contacts (requester_id, receiver_id, status)
                VALUES (?, ?, ?)
                """,
                (1, 2, "connected")
            )

            connection.commit()
            print("7. Invalid contact status test FAILED.")

        except sqlite3.IntegrityError:
            connection.rollback()
            print("7. Invalid contact status test PASSED.")

        # Test self-contact prevention
        try:
            connection.execute(
                """
                INSERT INTO contacts (requester_id, receiver_id, status)
                VALUES (?, ?, ?)
                """,
                (1, 1, "pending")
            )

            connection.commit()
            print("8. Self-contact test FAILED.")

        except sqlite3.IntegrityError:
            connection.rollback()
            print("8. Self-contact test PASSED.")

        connection.close()

        print("\nALL DATABASE TESTS COMPLETED!")


if __name__ == "__main__":
    test_database()