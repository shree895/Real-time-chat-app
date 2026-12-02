import streamlit as st

from modules.qr_generator import make_qr_png


def render():
    user = st.session_state.user
    username = user["username"]
    chatty_id = user["chatty_id"]
    png = make_qr_png(chatty_id)

    st.markdown(
        f"""
        <section class="page-hero profile-hero">
          <div class="page-eyebrow">ACCOUNT & IDENTITY</div>
          <div class="profile-hero-avatar">{username[:1].upper()}</div>
          <h1>@{username}</h1>
          <p>Your Chatty identity, ready to share.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.1, 1], gap="large")
    with left:
        st.markdown('<div class="section-kicker">ACCOUNT DETAILS</div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown("### Your account")
            st.markdown('<div class="profile-detail-label">USERNAME</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="profile-detail-value">@{username}</div>', unsafe_allow_html=True)
            st.divider()
            st.markdown('<div class="profile-detail-label">UNIQUE CHATTY ID</div>', unsafe_allow_html=True)
            st.code(chatty_id, language=None)
            st.caption("This ID lets other Chatty users connect with you.")
            st.download_button(
                "Download my Chatty ID",
                data=f"Username: @{username}\nChatty ID: {chatty_id}\n",
                file_name="chatty-profile.txt",
                mime="text/plain",
                use_container_width=True,
            )
    with right:
        st.markdown('<div class="section-kicker">YOUR SHAREABLE QR</div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown("### Scan to connect")
            st.image(png, width=240, caption="This QR code contains your Chatty ID.")
            st.download_button(
                "↓  Download QR code",
                data=png,
                file_name="chatty-qr.png",
                mime="image/png",
                use_container_width=True,
            )

    st.caption("Keep your Chatty ID private to the people you want to connect with.")
