import secrets
from database.db import get_connection


def generate_chatty_id():
    """Generate a unique Chatty ID."""

    conn = get_connection()

    try:
        while True:
            chatty_id = "CHAT-" + secrets.token_hex(4).upper()

            existing = conn.execute(
                """
                SELECT user_id
                FROM users
                WHERE chatty_id = ?
                """,
                (chatty_id,)
            ).fetchone()

            if existing is None:
                return chatty_id

    finally:
        conn.close()


def get_user_by_chatty_id(chatty_id):
    """Find a user using their Chatty ID."""

    conn = get_connection()

    try:
        user = conn.execute(
            """
            SELECT user_id, username, chatty_id
            FROM users
            WHERE chatty_id = ?
            """,
            (chatty_id.strip().upper(),)
        ).fetchone()

        return dict(user) if user else None

    finally:
        conn.close()
        