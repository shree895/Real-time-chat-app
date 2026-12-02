import streamlit as st

from modules.contacts import accept_request, get_contacts, get_pending_requests, send_connection_request


def render():
    user_id = st.session_state.user["user_id"]
    st.markdown(
        """
        <section class="page-hero contacts-hero">
          <div class="page-eyebrow">YOUR PEOPLE</div>
          <h1>Contacts</h1>
          <p>Grow your circle by connecting with a unique Chatty ID.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    people = get_contacts(user_id)
    st.metric("Connected people", len(people))

    st.markdown('<div class="section-kicker">ADD A CONNECTION</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("### Connect with a Chatty ID")
        st.caption("Ask your friend to share the ID shown on their Profile page.")
        with st.form("add_contact", clear_on_submit=True):
            chatty_id = st.text_input("Chatty ID", placeholder="CHAT-1A2B3C4D", max_chars=13)
            submitted = st.form_submit_button("＋  Send connection request", type="primary", use_container_width=True)
        if submitted:
            if not chatty_id.strip():
                st.warning("Enter a Chatty ID first.")
            else:
                ok, message = send_connection_request(user_id, chatty_id)
                (st.success if ok else st.error)(message)

    st.markdown('<div class="section-kicker">PENDING REQUESTS</div>', unsafe_allow_html=True)
    pending = get_pending_requests(user_id)
    if not pending:
        st.caption("No pending connection requests.")
    else:
        for request in pending:
            with st.container(border=True):
                left, right = st.columns([3, 1], vertical_alignment="center")
                with left:
                    st.markdown(f"**@{request['username']}**")
                    st.caption(request["chatty_id"])
                with right:
                    if st.button("Accept", key=f"accept-{request['contact_id']}", type="primary"):
                        ok, message = accept_request(request["contact_id"], user_id)
                        (st.success if ok else st.error)(message)
                        st.rerun()

    st.markdown('<div class="section-kicker">YOUR CONNECTIONS</div>', unsafe_allow_html=True)
    people = get_contacts(user_id)
    if not people:
        st.info("No connections yet. When someone accepts your request, they will appear here.")
    else:
        cols = st.columns(2, gap="medium")
        for index, person in enumerate(people):
            with cols[index % 2]:
                with st.container(border=True):
                    st.markdown(f"**@{person['username']}**")
                    st.caption(person["chatty_id"])
