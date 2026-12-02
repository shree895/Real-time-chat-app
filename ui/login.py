import streamlit as st

from modules.auth import login_user
from ui import auth_ui


def render():
    auth_ui.render_intro(
        "Welcome back",
        "Your private conversations are just one sign-in away.",
        eyebrow="YOUR SPACE. YOUR IDENTITY.",
    )

    left, center, right = st.columns([1, 1.35, 1])
    with center:
        with st.container(border=True, key="auth-login-card"):
            st.markdown("### Sign in to Chatty")
            st.caption("Use your Chatty username and password.")

            with st.form("login", clear_on_submit=False):
                username = st.text_input("Username", placeholder="Enter your username", autocomplete="username")
                password = st.text_input("Password", type="password", placeholder="Enter your password", autocomplete="current-password")
                submitted = st.form_submit_button("Log in  →", type="primary", use_container_width=True)

            if submitted:
                if not username.strip() or not password:
                    st.warning("Enter both your username and password.")
                else:
                    ok, result = login_user(username, password)
                    if ok:
                        st.session_state.user = result
                        st.session_state.pop("selected_contact_id", None)
                        st.rerun()
                    else:
                        st.error(result)

            st.markdown(
                '<div class="auth-footnote">Private by design · No phone number required</div>',
                unsafe_allow_html=True,
            )
