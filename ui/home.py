import streamlit as st

from modules.contacts import get_contacts, get_pending_requests
from modules.messaging import get_messages


def render():
    user = st.session_state.user
    user_id = user["user_id"]
    username = user["username"]
    contacts = get_contacts(user_id)
    pending = get_pending_requests(user_id)

    total_messages = sum(len(get_messages(user_id, person["user_id"])) for person in contacts)

    st.markdown(
        """
        <section class="page-hero home-hero">
          <div class="page-eyebrow">YOUR PRIVATE SPACE</div>
          <h1>Welcome to Chatty</h1>
          <p>Your people. Your conversations. Your space.</p>
          <div class="hero-orb hero-orb-one"></div>
          <div class="hero-orb hero-orb-two"></div>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.subheader(f"Welcome back, @{username}")
    st.caption(f"Your Chatty ID: {user['chatty_id']}")

    st.markdown('<div class="section-kicker">WORKSPACE OVERVIEW</div>', unsafe_allow_html=True)
    first, second, third = st.columns(3)
    first.metric("Your contacts", len(contacts))
    second.metric("Messages", total_messages)
    third.metric("Pending requests", len(pending))

    left, right = st.columns([1.35, 1], gap="large")
    with left:
        st.markdown('<div class="section-kicker">YOUR CONNECTIONS</div>', unsafe_allow_html=True)
        if contacts:
            for person in contacts[:6]:
                with st.container(border=True):
                    st.markdown(f"**@{person['username']}**")
                    st.caption(person["chatty_id"])
        else:
            st.info("No accepted contacts yet. Add someone using their Chatty ID.")
    with right:
        st.markdown('<div class="section-kicker">YOUR CHATTY ID</div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown("### Your unique identity")
            st.code(user["chatty_id"], language=None)
            st.caption("Share this ID so other users can send you a connection request.")
            st.download_button(
                "Download my ID",
                data=f"Username: @{username}\\nChatty ID: {user['chatty_id']}\\n",
                file_name="my-chatty-id.txt",
                mime="text/plain",
                use_container_width=True,
            )

    st.markdown('<div class="section-kicker">PENDING CONNECTION REQUESTS</div>', unsafe_allow_html=True)
    if pending:
        st.info(f"You have {len(pending)} request(s). Open Contacts to review and accept them.")
    else:
        st.caption("No pending requests.")
