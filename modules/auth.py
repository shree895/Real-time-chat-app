import sqlite3
import bcrypt

from database.db import get_connection
from modules.users import generate_chatty_id


def register_user(username, password):

    username = username.strip()

    if len(username) < 3:
        return False, "Username must have at least 3 characters."

    if len(password) < 8:
        return False, "Password must have at least 8 characters."

    # Hash the password before storing it.
    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    chatty_id = generate_chatty_id()

    conn = get_connection()

    try:
        conn.execute(
            """
            INSERT INTO users
            (username, chatty_id, password_hash)
            VALUES (?, ?, ?)
            """,
            (username, chatty_id, password_hash)
        )

        conn.commit()

        return True, {
            "username": username,
            "chatty_id": chatty_id
        }

    except sqlite3.IntegrityError:
        return False, "Username or Chatty ID already exists."

    finally:
        conn.close()


def login_user(username, password):

    conn = get_connection()

    try:
        user = conn.execute(
            """
            SELECT user_id, username, chatty_id, password_hash
            FROM users
            WHERE username = ?
            """,
            (username.strip(),)
        ).fetchone()

    finally:
        conn.close()

    if user is None:
        return False, "Invalid username or password."

    password_matches = bcrypt.checkpw(
        password.encode("utf-8"),
        user["password_hash"].encode("utf-8")
    )

    if not password_matches:
        return False, "Invalid username or password."

    return True, {
        "user_id": user["user_id"],
        "username": user["username"],
        "chatty_id": user["chatty_id"]
    }