import streamlit as st

from modules.auth import register_user
from ui import auth_ui


def render():
    auth_ui.render_intro(
        "Create your Chatty ID",
        "Start connecting privately. No phone number needed.",
        eyebrow="A FRESH START",
    )

    left, center, right = st.columns([1, 1.35, 1])
    with center:
        with st.container(border=True, key="auth-register-card"):
            st.markdown("### Create your account")
            st.caption("Choose a username and a strong password.")

            with st.form("register", clear_on_submit=False):
                username = st.text_input("Username", placeholder="Choose a username", autocomplete="username")
                password = st.text_input("Password", type="password", placeholder="Create a password", autocomplete="new-password")
                confirm = st.text_input("Confirm password", type="password", placeholder="Enter your password again", autocomplete="new-password")
                submitted = st.form_submit_button("Create account  →", type="primary", use_container_width=True)

            if submitted:
                clean_username = username.strip()
                if not clean_username or not password or not confirm:
                    st.warning("Complete all three fields to create your account.")
                elif password != confirm:
                    st.error("Your passwords do not match. Please try again.")
                else:
                    ok, result = register_user(clean_username, password)
                    if ok:
                        st.session_state["registration_result"] = result
                        st.success("Account created successfully!")
                    else:
                        st.error(result)

            created = st.session_state.get("registration_result")
            if created:
                st.markdown("#### Your new Chatty ID")
                st.code(created["chatty_id"], language=None)
                st.caption("Save this ID and share it with people you want to connect with.")
                st.download_button(
                    "Download my Chatty ID",
                    data=f"Username: @{created['username']}\\nChatty ID: {created['chatty_id']}\\n",
                    file_name="my-chatty-id.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
                st.info("Your account is ready. Switch to Log in to enter Chatty.")

            st.markdown(
                '<div class="auth-footnote">Your Chatty ID is generated automatically when your account is created.</div>',
                unsafe_allow_html=True,
            )
