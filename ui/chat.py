import streamlit as st

from modules.contacts import get_contacts
from modules.messaging import get_messages, send_message


def _send_message(sender_id, receiver_id):
    content = st.session_state.get("chat_message_draft", "").strip()
    if not content:
        st.session_state["chat_send_feedback"] = (False, "Write a message before sending.")
        return
    ok, message = send_message(sender_id, receiver_id, content)
    st.session_state["chat_send_feedback"] = (ok, message)
    if ok:
        # Streamlit callbacks run before widgets are instantiated on rerun.
        st.session_state["chat_message_draft"] = ""


@st.fragment(run_every="3s")
def conversation(me_id, other_id):
    messages = get_messages(me_id, other_id)
    with st.container(height=430, border=True, key="chat-history"):
        if not messages:
            st.info("Your conversation starts here. Send the first message below.")
        for message in messages:
            mine = message["sender_id"] == me_id
            with st.chat_message("user" if mine else "assistant"):
                st.caption(f"You · {message['created_at']}" if mine else f"Contact · {message['created_at']}")
                st.write(message["content"])


def render():
    user = st.session_state.user
    me_id = user["user_id"]
    st.markdown(
        """
        <div class="chat-page-heading">
          <div class="chat-page-eyebrow">PRIVATE MESSAGING</div>
          <h1>Chats</h1>
          <p>Your conversations, without sharing your phone number.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    contacts = get_contacts(me_id)
    if not contacts:
        st.info("You don't have accepted contacts yet. Add someone from Contacts and wait for them to accept.")
        return

    contact_by_id = {person["user_id"]: person for person in contacts}
    contact_ids = list(contact_by_id)
    if st.session_state.get("selected_contact_id") not in contact_by_id:
        st.session_state["selected_contact_id"] = contact_ids[0]

    selected_id = st.selectbox(
        "Choose a conversation",
        contact_ids,
        format_func=lambda value: f"@{contact_by_id[value]['username']} · {contact_by_id[value]['chatty_id']}",
        key="selected_contact_id",
    )
    selected = contact_by_id[selected_id]

    st.markdown(
        f"""
        <div class="chat-contact-bar">
          <div class="chat-contact-avatar">{selected['username'][:1].upper()}</div>
          <div class="chat-contact-details">
            <div class="chat-contact-name">@{selected['username']}</div>
            <div class="chat-contact-id">{selected['chatty_id']}</div>
          </div>
          <div class="chat-contact-private">PRIVATE CHAT</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    conversation(me_id, selected_id)

    st.markdown('<div class="chat-composer-label">WRITE A MESSAGE</div>', unsafe_allow_html=True)
    input_col, send_col = st.columns([5, 1], vertical_alignment="bottom")
    with input_col:
        st.text_input(
            "Message",
            key="chat_message_draft",
            placeholder=f"Write something to @{selected['username']}…",
            label_visibility="collapsed",
            max_chars=2000,
        )
    with send_col:
        st.button("Send  ➤", key="chat_send_button", type="primary",
                  use_container_width=True, on_click=_send_message,
                  args=(me_id, selected_id))

    feedback = st.session_state.pop("chat_send_feedback", None)
    if feedback:
        (st.success if feedback[0] else st.warning)(feedback[1])
