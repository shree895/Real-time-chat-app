from database.db import get_connection
from modules.users import get_user_by_chatty_id


def send_connection_request(requester_id, receiver_chatty_id):

    receiver = get_user_by_chatty_id(receiver_chatty_id)

    if receiver is None:
        return False, "User not found."

    receiver_id = receiver["user_id"]

    if requester_id == receiver_id:
        return False, "You cannot connect with yourself."

    conn = get_connection()

    try:
        existing = conn.execute(
            """
            SELECT contact_id, status
            FROM contacts
            WHERE
                (requester_id = ? AND receiver_id = ?)
                OR
                (requester_id = ? AND receiver_id = ?)
            """,
            (requester_id, receiver_id, receiver_id, requester_id)
        ).fetchone()

        if existing:
            return False, "Connection request already exists."

        conn.execute(
            """
            INSERT INTO contacts
            (requester_id, receiver_id, status)
            VALUES (?, ?, 'pending')
            """,
            (requester_id, receiver_id)
        )

        conn.commit()

        return True, "Connection request sent."

    finally:
        conn.close()


def get_pending_requests(user_id):

    conn = get_connection()

    try:
        requests = conn.execute(
            """
            SELECT
                contacts.contact_id,
                users.username,
                users.chatty_id,
                contacts.created_at
            FROM contacts
            JOIN users
                ON users.user_id = contacts.requester_id
            WHERE contacts.receiver_id = ?
              AND contacts.status = 'pending'
            """,
            (user_id,)
        ).fetchall()

        return [dict(request) for request in requests]

    finally:
        conn.close()


def accept_request(contact_id, current_user_id):

    conn = get_connection()

    try:
        result = conn.execute(
            """
            UPDATE contacts
            SET status = 'accepted'
            WHERE contact_id = ?
              AND receiver_id = ?
              AND status = 'pending'
            """,
            (contact_id, current_user_id)
        )

        conn.commit()

        if result.rowcount > 0:
            return True, "Connection accepted."

        return False, "Request not found or not authorized."

    finally:
        conn.close()


def get_contacts(user_id):

    conn = get_connection()

    try:
        contacts = conn.execute(
            """
            SELECT users.user_id, users.username, users.chatty_id
            FROM contacts
            JOIN users
            ON users.user_id =
                CASE
                    WHEN contacts.requester_id = ?
                    THEN contacts.receiver_id
                    ELSE contacts.requester_id
                END
            WHERE
                (contacts.requester_id = ? OR contacts.receiver_id = ?)
                AND contacts.status = 'accepted'
            """,
            (user_id, user_id, user_id)
        ).fetchall()

        return [dict(contact) for contact in contacts]

    finally:
        conn.close()
        