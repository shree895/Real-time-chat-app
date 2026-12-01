from database.db import get_connection


def send_message(sender_id, receiver_id, content):

    content = content.strip()

    if not content:
        return False, "Message cannot be empty."

    if len(content) > 2000:
        return False, "Message is too long."

    conn = get_connection()

    try:
        connection = conn.execute(
            """
            SELECT contact_id
            FROM contacts
            WHERE (
                (requester_id = ? AND receiver_id = ?)
                OR
                (requester_id = ? AND receiver_id = ?)
            )
            AND status = 'accepted'
            """,
            (sender_id, receiver_id, receiver_id, sender_id)
        ).fetchone()

        if connection is None:
            return False, "Users are not connected."

        conn.execute(
            """
            INSERT INTO messages
            (sender_id, receiver_id, content)
            VALUES (?, ?, ?)
            """,
            (sender_id, receiver_id, content)
        )

        conn.commit()

        return True, "Message sent."

    finally:
        conn.close()


def get_messages(user_id, other_user_id):

    conn = get_connection()

    try:
        # Only allow message retrieval between accepted contacts.
        connection = conn.execute(
            """
            SELECT contact_id
            FROM contacts
            WHERE (
                (requester_id = ? AND receiver_id = ?)
                OR
                (requester_id = ? AND receiver_id = ?)
            )
            AND status = 'accepted'
            """,
            (user_id, other_user_id, other_user_id, user_id)
        ).fetchone()

        if connection is None:
            return []

        messages = conn.execute(
            """
            SELECT
                message_id,
                sender_id,
                receiver_id,
                content,
                created_at
            FROM messages
            WHERE
                (sender_id = ? AND receiver_id = ?)
                OR
                (sender_id = ? AND receiver_id = ?)
            ORDER BY message_id ASC
            LIMIT 200
            """,
            (user_id, other_user_id, other_user_id, user_id)
        ).fetchall()

        return [dict(message) for message in messages]

    finally:
        conn.close()