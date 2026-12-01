from modules.auth import register_user, login_user
from modules.contacts import (
    send_connection_request,
    get_pending_requests,
    accept_request,
    get_contacts
)
from modules.messaging import send_message, get_messages


print("\n========== CHATTY BACKEND TEST ==========\n")

# 1. Register two users
user1_name = "shree_test_01"
user2_name = "kunjan_test_01"

success1, result1 = register_user(user1_name, "ShreePass123")
success2, result2 = register_user(user2_name, "KunjanPass123")

print("Registration 1:", success1, result1)
print("Registration 2:", success2, result2)

if not success1 or not success2:
    print("Registration test failed. Try different usernames if they already exist.")
    raise SystemExit

# 2. Login
login1, user1 = login_user(user1_name, "ShreePass123")
login2, user2 = login_user(user2_name, "KunjanPass123")

print("\nLogin 1:", login1)
print("Login 2:", login2)

if not login1 or not login2:
    raise SystemExit("Login test failed.")

# 3. Send connection request
success, message = send_connection_request(
    user1["user_id"],
    user2["chatty_id"]
)

print("\nConnection request:", success, message)

# 4. Check incoming requests
pending = get_pending_requests(user2["user_id"])
print("\nPending requests:", pending)

if not pending:
    raise SystemExit("Pending request test failed.")

# 5. Accept the request
contact_id = pending[0]["contact_id"]

success, message = accept_request(
    contact_id,
    user2["user_id"]
)

print("\nAccept request:", success, message)

# 6. Retrieve accepted contacts
contacts = get_contacts(user1["user_id"])
print("\nContacts:", contacts)

# 7. Send a message
success, message = send_message(
    user1["user_id"],
    user2["user_id"],
    "Hello from Chatty!"
)

print("\nSend message:", success, message)

# 8. Retrieve messages
messages = get_messages(
    user2["user_id"],
    user1["user_id"]
)

print("\nConversation:", messages)

print("\n========== TEST COMPLETED ==========\n")