"""Shared visual components for Chatty login and registration screens."""
import streamlit as st


def render_styles():
    st.markdown(
        """
        <style>
        /* Auth-only animated atmosphere. The selected theme colours come from theme.py. */
        [data-testid="stAppViewContainer"] {
            background-size: 180% 180% !important;
            animation: chatty-auth-gradient 16s ease infinite;
        }
        @keyframes chatty-auth-gradient {
            0%, 100% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
        }

        .auth-intro {
            text-align: center;
            margin: .3rem auto 1.1rem;
            max-width: 680px;
        }
        .auth-eyebrow {
            display: inline-block;
            color: var(--ct-accent, #A5B4FC);
            font-size: .72rem;
            font-weight: 800;
            letter-spacing: .20em;
            text-transform: uppercase;
            margin-bottom: .45rem;
        }
        .auth-title {
            color: #FFFFFF !important;
            font-size: clamp(2rem, 4vw, 3rem);
            font-weight: 850;
            letter-spacing: -.045em;
            line-height: 1.08;
            margin: .2rem 0 .55rem;
            text-shadow: 0 5px 24px rgba(0,0,0,.32);
        }
        .auth-subtitle {
            color: #D5DEED !important;
            font-size: 1rem;
            line-height: 1.55;
            margin: 0 auto;
        }
        .auth-mascot-wrap {
            height: 142px;
            display: flex;
            justify-content: center;
            align-items: center;
            position: relative;
            margin: 0 auto .45rem;
            perspective: 700px;
        }
        .auth-mascot {
            width: 112px;
            height: 112px;
            filter: drop-shadow(0 16px 24px rgba(0,0,0,.38))
                    drop-shadow(0 0 22px rgba(129,140,248,.28));
            animation: mascot-float 4s ease-in-out infinite;
            transform-style: preserve-3d;
        }
        .auth-bubble {
            position: absolute;
            display: grid;
            place-items: center;
            width: 38px;
            height: 34px;
            border-radius: 13px;
            background: rgba(17,27,45,.94);
            color: #FFFFFF;
            border: 1px solid rgba(255,255,255,.24);
            box-shadow: 0 10px 22px rgba(0,0,0,.28);
            font-size: 1.1rem;
            font-weight: 800;
        }
        .auth-bubble.left { left: calc(50% - 94px); top: 22px; animation: bubble-float 3.4s ease-in-out infinite; }
        .auth-bubble.right { right: calc(50% - 100px); bottom: 17px; animation: bubble-float 3.8s ease-in-out -1.1s infinite; }
        @keyframes mascot-float {
            0%,100% { transform: translateY(0) rotateY(-7deg); }
            50% { transform: translateY(-8px) rotateY(7deg); }
        }
        @keyframes bubble-float {
            0%,100% { transform: translateY(0) rotate(-5deg); }
            50% { transform: translateY(-7px) rotate(5deg); }
        }

        /* Stable keyed wrappers give the login and registration cards distinct targets. */
        .st-key-auth-login-card, .st-key-auth-register-card {
            max-width: 570px;
            margin: .5rem auto 1rem;
            padding: clamp(1.1rem, 3vw, 2rem) !important;
            background: rgba(12, 20, 36, .88) !important;
            border: 1px solid rgba(226,232,240,.22) !important;
            border-radius: 25px !important;
            box-shadow:
                0 24px 65px rgba(0,0,0,.40),
                0 0 34px rgba(var(--ct-accent-rgb, 165,180,252),.12),
                inset 0 1px 0 rgba(255,255,255,.10) !important;
            backdrop-filter: blur(20px);
            transform: perspective(1100px) rotateX(0deg) translateY(0);
            transform-style: preserve-3d;
            transition: transform .28s ease, box-shadow .28s ease, border-color .28s ease;
        }
        .st-key-auth-login-card:hover, .st-key-auth-register-card:hover {
            transform: perspective(1100px) rotateX(1.2deg) translateY(-5px);
            border-color: rgba(var(--ct-accent-rgb,165,180,252),.48) !important;
            box-shadow:
                0 32px 75px rgba(0,0,0,.48),
                0 0 42px rgba(var(--ct-accent-rgb,165,180,252),.20),
                inset 0 1px 0 rgba(255,255,255,.12) !important;
        }
        .st-key-auth-login-card h3, .st-key-auth-register-card h3 {
            color: #FFFFFF !important;
            font-size: 1.25rem;
            margin-bottom: .25rem;
        }
        .st-key-auth-login-card [data-testid="stWidgetLabel"] p,
        .st-key-auth-register-card [data-testid="stWidgetLabel"] p {
            color: #E5ECF7 !important;
            font-weight: 650 !important;
        }
        .st-key-auth-login-card [data-testid="stTextInput"] input,
        .st-key-auth-register-card [data-testid="stTextInput"] input {
            min-height: 48px;
            background: #0A1425 !important;
            border: 1px solid rgba(203,213,225,.28) !important;
            border-radius: 13px !important;
            color: #FFFFFF !important;
            transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
        }
        .st-key-auth-login-card [data-testid="stTextInput"] input:focus,
        .st-key-auth-register-card [data-testid="stTextInput"] input:focus {
            border-color: var(--ct-accent) !important;
            box-shadow: 0 0 0 3px rgba(var(--ct-accent-rgb,165,180,252),.22),
                        0 0 18px rgba(var(--ct-accent-rgb,165,180,252),.14) !important;
            transform: translateY(-1px);
        }
        .st-key-auth-login-card [data-testid="stFormSubmitButton"] button,
        .st-key-auth-register-card [data-testid="stFormSubmitButton"] button {
            min-height: 49px;
            border-radius: 13px !important;
            font-size: 1rem !important;
            letter-spacing: .01em;
            animation: auth-button-glow 3.5s ease-in-out infinite;
        }
        @keyframes auth-button-glow {
            0%,100% { box-shadow: 0 8px 20px rgba(var(--ct-accent-rgb,165,180,252),.20); }
            50% { box-shadow: 0 10px 28px rgba(var(--ct-accent-rgb,165,180,252),.38); }
        }
        .auth-footnote {
            text-align: center;
            color: #B9C6D8 !important;
            font-size: .82rem;
            margin-top: .9rem;
        }
        @media (max-width: 700px) {
            .auth-mascot-wrap { height: 112px; }
            .auth-mascot { width: 88px; height: 88px; }
            .auth-bubble.left { left: calc(50% - 78px); }
            .auth-bubble.right { right: calc(50% - 82px); }
            .st-key-auth-login-card, .st-key-auth-register-card { margin: .25rem .1rem .8rem; border-radius: 19px !important; }
        }
        @media (prefers-reduced-motion: reduce) {
            [data-testid="stAppViewContainer"],
            .auth-mascot, .auth-bubble,
            .st-key-auth-login-card, .st-key-auth-register-card,
            .st-key-auth-login-card [data-testid="stFormSubmitButton"] button,
            .st-key-auth-register-card [data-testid="stFormSubmitButton"] button {
                animation: none !important;
                transition: none !important;
                transform: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_mascot():
    """Render a small original inline SVG mascot; it contains no user-provided text."""
    st.markdown(
        """
        <div class="auth-mascot-wrap" aria-label="Chatty friendly chat mascot">
          <span class="auth-bubble left" aria-hidden="true">•••</span>
          <svg class="auth-mascot" viewBox="0 0 140 140" role="img"
               aria-label="A friendly purple chat creature">
            <defs>
              <linearGradient id="chattyBody" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="#A5B4FC"/>
                <stop offset="52%" stop-color="#818CF8"/>
                <stop offset="100%" stop-color="#7C3AED"/>
              </linearGradient>
              <linearGradient id="chattyShine" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#FFFFFF" stop-opacity=".65"/>
                <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
              </linearGradient>
            </defs>
            <ellipse cx="70" cy="124" rx="37" ry="7" fill="#020617" opacity=".28"/>
            <path d="M25 56 Q25 25 57 22 L84 22 Q116 25 116 57 L116 84 Q116 112 87 116 L65 116 L43 130 L46 111 Q25 101 25 80Z"
                  fill="url(#chattyBody)" stroke="#DDE4FF" stroke-opacity=".8" stroke-width="3"/>
            <path d="M34 55 Q39 29 66 29 L87 29 Q105 32 108 51"
                  fill="none" stroke="url(#chattyShine)" stroke-width="8" stroke-linecap="round"/>
            <ellipse cx="55" cy="70" rx="5.5" ry="8" fill="#111827"/>
            <ellipse cx="86" cy="70" rx="5.5" ry="8" fill="#111827"/>
            <circle cx="53" cy="67" r="1.8" fill="#FFFFFF"/>
            <circle cx="84" cy="67" r="1.8" fill="#FFFFFF"/>
            <path d="M60 88 Q70 98 82 87" fill="none" stroke="#312E81" stroke-width="4" stroke-linecap="round"/>
            <circle cx="42" cy="83" r="5" fill="#FDA4AF" opacity=".8"/>
            <circle cx="98" cy="83" r="5" fill="#FDA4AF" opacity=".8"/>
            <path d="M104 29 L111 16 L119 31" fill="#A5B4FC" stroke="#E0E7FF" stroke-width="2"/>
          </svg>
          <span class="auth-bubble right" aria-hidden="true">✦</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_intro(title, subtitle, eyebrow="PRIVATE MESSAGING"):
    render_styles()
    render_mascot()
    st.markdown(
        f"""
        <div class="auth-intro">
          <div class="auth-eyebrow">{eyebrow}</div>
          <div class="auth-title">{title}</div>
          <p class="auth-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
