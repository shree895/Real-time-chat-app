import streamlit as st

from ui import chat, contacts, home, login, profile, register, theme
from database.db import initialize_database

# Initialize the existing database before any screen calls the backend.
initialize_database()

st.set_page_config(
    page_title="Chatty",
    page_icon="💬",
    layout="wide",
)

theme.initialize_theme_state()
theme.apply_theme()

PAGES = {
    "Home": home,
    "Chats": chat,
    "Contacts": contacts,
    "Profile": profile,
}


def logout():
    selected_theme = st.session_state.get("chatty_theme", theme.DEFAULT_THEME)
    st.session_state.clear()
    st.session_state["chatty_theme"] = selected_theme
    st.session_state[theme.SELECTOR_KEY] = selected_theme


user = st.session_state.get("user")

if user is None:
    left, right = st.columns([3, 1])
    with left:
        st.title("💬 Chatty")
        st.caption("Connect without sharing your phone number.")
    with right:
        theme.render_selector("Visual theme")

    auth_mode = st.radio(
        "Account access",
        ["Log in", "Create account"],
        horizontal=True,
        key="auth_mode",
        label_visibility="collapsed",
    )
    if auth_mode == "Log in":
        login.render()
    else:
        register.render()
else:
    with st.sidebar:
        with st.container(key="workspace-brand"):
            st.markdown(
                '<div class="workspace-logo"><span class="workspace-logo-mark">◇</span>'
                '<span>CHATTY</span></div>'
                '<div class="workspace-tagline">PRIVATE MESSAGING SPACE</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="workspace-user">@{user["username"]}</div>',
                unsafe_allow_html=True,
            )

        st.markdown(
            '<div class="workspace-section-label">WORKSPACE</div>',
            unsafe_allow_html=True,
        )

        page_icons = {
            "Home": "⌂",
            "Chats": "◌",
            "Contacts": "♧",
            "Profile": "◎",
        }
        with st.container(key="workspace-nav"):
            page = st.radio(
                "Workspace",
                list(PAGES),
                format_func=lambda name: f"{page_icons[name]}   {name}",
                key="page",
                label_visibility="collapsed",
            )

        st.markdown('<div class="workspace-sidebar-spacer"></div>',
                    unsafe_allow_html=True)
        theme.render_selector("Visual theme")
        st.button("↪  Log out", on_click=logout, use_container_width=True)

    PAGES[page].render()
