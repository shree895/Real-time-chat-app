"""Stable, session-persistent themes and readable global styling for Chatty."""
import streamlit as st

THEMES = {
    "Aurora": {"start": "#4F46E5", "end": "#7C3AED", "accent": "#A5B4FC", "accent_rgb": "165, 180, 252"},
    "Sunset": {"start": "#BE185D", "end": "#C2410C", "accent": "#FDA4AF", "accent_rgb": "253, 164, 175"},
    "Ocean": {"start": "#1E3A8A", "end": "#0F766E", "accent": "#67E8F9", "accent_rgb": "103, 232, 249"},
    "Emerald": {"start": "#065F46", "end": "#115E59", "accent": "#6EE7B7", "accent_rgb": "110, 231, 183"},
    "Midnight": {"start": "#0F172A", "end": "#581C87", "accent": "#D8B4FE", "accent_rgb": "216, 180, 254"},
}
DEFAULT_THEME = "Aurora"
SELECTOR_KEY = "chatty_theme_selector"


def initialize_theme_state():
    """Initialize theme and selector state before any page is rendered."""
    if st.session_state.get("chatty_theme") not in THEMES:
        st.session_state["chatty_theme"] = DEFAULT_THEME
    if SELECTOR_KEY not in st.session_state:
        st.session_state[SELECTOR_KEY] = st.session_state["chatty_theme"]


def _sync_theme_from_selector():
    """Streamlit runs this callback before rerunning the app top-to-bottom."""
    selected = st.session_state.get(SELECTOR_KEY, DEFAULT_THEME)
    if selected in THEMES:
        st.session_state["chatty_theme"] = selected


def get_theme_name():
    name = st.session_state.get("chatty_theme", DEFAULT_THEME)
    return name if name in THEMES else DEFAULT_THEME


def render_selector(label="Choose your theme"):
    initialize_theme_state()
    st.selectbox(
        label,
        list(THEMES.keys()),
        key=SELECTOR_KEY,
        on_change=_sync_theme_from_selector,
        help="The selected theme stays active on every Chatty screen.",
    )


def apply_theme():
    """Use deterministic theme colours and dark, high-contrast component surfaces."""
    initialize_theme_state()
    selected = THEMES[get_theme_name()]
    start, end = selected["start"], selected["end"]
    accent, accent_rgb = selected["accent"], selected["accent_rgb"]

    st.markdown(
        f"""
        <style>
        :root {{
          color-scheme: dark;
          --ct-start: {start};
          --ct-end: {end};
          --ct-accent: {accent};
          --ct-accent-rgb: {accent_rgb};
          --ct-bg: #080D18;
          --ct-panel: #111B2D;
          --ct-panel-2: #17243A;
          --ct-input: #0C1628;
          --ct-text: #F8FAFC;
          --ct-muted: #C1CDDC;
          --ct-border: rgba(226,232,240,.20);
        }}

        html, body, [data-testid="stAppViewContainer"] {{
          background: #080D18 !important;
          color: var(--ct-text) !important;
        }}
        [data-testid="stAppViewContainer"] {{
          background:
            radial-gradient(ellipse at 12% 8%, {start}55 0%, transparent 42%),
            radial-gradient(ellipse at 88% 90%, {end}45 0%, transparent 44%),
            linear-gradient(135deg, #080D18 0%, #0B1220 58%, #101827 100%) !important;
          background-attachment: fixed !important;
        }}
        [data-testid="stHeader"] {{ background: rgba(8,13,24,.88) !important; }}
        [data-testid="stMain"], [data-testid="stMainBlockContainer"] {{
          color: var(--ct-text) !important;
        }}
        [data-testid="stMainBlockContainer"] {{
          max-width: 1180px; padding-top: 2rem; padding-bottom: 3rem;
        }}

        /* Sidebar */
        [data-testid="stSidebar"] {{
          background: linear-gradient(160deg, {start}55 0%, #101827 48%, {end}40 100%) !important;
          border-right: 1px solid var(--ct-border) !important;
        }}
        [data-testid="stSidebar"] * {{ color: var(--ct-text) !important; }}

        /* Typography: readable off-white, muted labels */
        h1, h2, h3, h4, h5, p, label,
        [data-testid="stMarkdownContainer"],
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li,
        [data-testid="stWidgetLabel"] p,
        [data-testid="stCaptionContainer"] p {{
          color: var(--ct-text) !important;
        }}
        [data-testid="stCaptionContainer"] p, .stCaption {{
          color: var(--ct-muted) !important;
        }}
        [data-testid="stHelp"] {{ color: var(--ct-muted) !important; }}

        /* Cards and bordered containers */
        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stForm"],
        [data-testid="stExpander"],
        [data-testid="stMetric"] {{
          background: rgba(17,27,45,.94) !important;
          color: var(--ct-text) !important;
          border: 1px solid var(--ct-border) !important;
          border-radius: 16px !important;
          box-shadow: 0 12px 30px rgba(0,0,0,.26),
                      inset 0 1px 0 rgba(255,255,255,.04) !important;
        }}
        [data-testid="stMetric"] {{ padding: 14px 16px !important; }}
        [data-testid="stMetricLabel"], [data-testid="stMetricValue"],
        [data-testid="stMetricDelta"] {{ color: var(--ct-text) !important; }}

        /* All form controls stay dark; no pale fill with white text */
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stNumberInput"] input,
        [data-testid="stDateInput"] input {{
          background: var(--ct-input) !important;
          color: #F8FAFC !important;
          -webkit-text-fill-color: #F8FAFC !important;
          caret-color: #FFFFFF !important;
          border: 1px solid rgba(203,213,225,.30) !important;
          border-radius: 11px !important;
        }}
        [data-testid="stTextInput"] input::placeholder,
        [data-testid="stTextArea"] textarea::placeholder {{
          color: #AEBBCD !important; opacity: 1 !important;
          -webkit-text-fill-color: #AEBBCD !important;
        }}
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div {{
          background: var(--ct-input) !important;
          border-color: rgba(203,213,225,.30) !important;
          color: #F8FAFC !important;
        }}
        [data-baseweb="select"] *, [role="listbox"] *,
        [role="option"] {{ color: #F8FAFC !important; }}
        [role="listbox"], [role="option"] {{ background: #111B2D !important; }}
        [role="option"]:hover {{ background: #263653 !important; }}
        input:focus, textarea:focus, [data-baseweb="select"]:focus-within {{
          border-color: var(--ct-accent) !important;
          box-shadow: 0 0 0 3px rgba({accent_rgb},.22) !important;
        }}

        /* Buttons */
        [data-testid="stButton"] button,
        [data-testid="stFormSubmitButton"] button,
        [data-testid="stDownloadButton"] button {{
          color: #FFFFFF !important;
          background: linear-gradient(110deg, {start}, {end}) !important;
          border: 1px solid rgba(255,255,255,.20) !important;
          border-radius: 11px !important;
          font-weight: 650 !important;
          box-shadow: 0 7px 18px rgba({accent_rgb},.17) !important;
          transition: transform .16s ease, box-shadow .16s ease !important;
        }}
        [data-testid="stButton"] button:hover,
        [data-testid="stFormSubmitButton"] button:hover,
        [data-testid="stDownloadButton"] button:hover {{
          transform: translateY(-2px);
          box-shadow: 0 10px 24px rgba({accent_rgb},.28) !important;
        }}
        button:focus-visible, a:focus-visible {{
          outline: 3px solid var(--ct-accent) !important; outline-offset: 3px !important;
        }}

        /* Status/confirmation messages: force dark surface AND readable text.
           This fixes Streamlit's default pale success/info/warning/error cards. */
        [data-testid="stAlert"],
        [data-testid="stNotification"],
        [role="alert"] {{
          background: #142238 !important;
          color: #F8FAFC !important;
          border: 1px solid rgba(203,213,225,.24) !important;
          border-radius: 12px !important;
        }}
        [data-testid="stAlert"] *,
        [data-testid="stNotification"] *,
        [role="alert"] * {{
          color: #F8FAFC !important;
          -webkit-text-fill-color: #F8FAFC !important;
        }}
        [data-testid="stAlert"] p,
        [data-testid="stNotification"] p {{ color: #F8FAFC !important; }}

        /* Chat screen: compact contact header, readable bubbles and composer */
        .chat-page-heading {{
          margin: 0 0 1.2rem;
          padding: 1.2rem 1.35rem;
          border: 1px solid var(--ct-border);
          border-radius: 20px;
          background: linear-gradient(120deg, rgba(17,27,45,.96), rgba(20,31,52,.88));
          box-shadow: 0 14px 32px rgba(0,0,0,.22), inset 0 1px 0 rgba(255,255,255,.05);
        }}
        .chat-page-eyebrow {{
          color: var(--ct-accent) !important;
          font-size: .68rem;
          font-weight: 850;
          letter-spacing: .18em;
        }}
        .chat-page-heading h1 {{
          color: #FFFFFF !important;
          margin: .25rem 0 .2rem;
          font-size: clamp(1.8rem, 4vw, 2.45rem);
        }}
        .chat-page-heading p {{
          color: #C7D3E4 !important;
          margin: 0;
        }}
        .chat-contact-bar {{
          display: flex;
          align-items: center;
          gap: .85rem;
          padding: .85rem 1rem;
          margin: .75rem 0;
          border-radius: 16px;
          background: rgba(17,27,45,.96);
          border: 1px solid var(--ct-border);
          box-shadow: 0 10px 24px rgba(0,0,0,.20), inset 0 1px 0 rgba(255,255,255,.05);
        }}
        .chat-contact-avatar {{
          display: grid;
          place-items: center;
          flex: 0 0 43px;
          height: 43px;
          border-radius: 14px;
          color: #FFFFFF !important;
          font-size: 1.05rem;
          font-weight: 850;
          background: linear-gradient(135deg, var(--ct-start), var(--ct-end));
          box-shadow: 0 6px 16px rgba(var(--ct-accent-rgb),.24);
        }}
        .chat-contact-details {{ min-width: 0; flex: 1; }}
        .chat-contact-name {{ color: #FFFFFF !important; font-weight: 800; }}
        .chat-contact-id {{ color: #B9C7D9 !important; font-size: .76rem; }}
        .chat-contact-private {{
          color: var(--ct-accent) !important;
          font-size: .65rem;
          font-weight: 850;
          letter-spacing: .12em;
          padding: .4rem .55rem;
          border-radius: 8px;
          background: rgba(var(--ct-accent-rgb),.10);
          border: 1px solid rgba(var(--ct-accent-rgb),.22);
        }}
        .chat-conversation-heading {{
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: .8rem;
          padding: .3rem .15rem .7rem;
        }}
        .chat-conversation-title {{ color: #FFFFFF !important; font-weight: 850; font-size: 1rem; }}
        .chat-conversation-subtitle {{ color: #B9C7D9 !important; font-size: .78rem; }}
        .chat-live-indicator {{
          display: inline-flex;
          align-items: center;
          gap: .4rem;
          color: #BFEBD8 !important;
          font-size: .65rem;
          font-weight: 850;
          letter-spacing: .10em;
        }}
        .chat-live-indicator span {{
          width: 7px; height: 7px; border-radius: 50%;
          background: #34D399;
          box-shadow: 0 0 10px rgba(52,211,153,.75);
        }}
        [data-testid="stVerticalBlockBorderWrapper"]:has(.chat-empty-state) {{
          background: rgba(11,19,33,.92) !important;
          border: 1px solid var(--ct-border) !important;
          border-radius: 18px !important;
        }}
        .chat-empty-state {{
          min-height: 300px;
          display: flex;
          flex-direction: column;
          justify-content: center;
          align-items: center;
          text-align: center;
          padding: 2rem 1rem;
        }}
        .chat-empty-icon {{
          display: grid;
          place-items: center;
          width: 66px; height: 66px;
          margin-bottom: 1rem;
          border-radius: 22px;
          color: #FFFFFF !important;
          font-size: 1.8rem;
          background: linear-gradient(135deg, var(--ct-start), var(--ct-end));
          box-shadow: 0 12px 28px rgba(var(--ct-accent-rgb),.28);
        }}
        .chat-empty-title {{ color: #FFFFFF !important; font-weight: 850; font-size: 1.1rem; }}
        .chat-empty-copy {{ color: #B9C7D9 !important; font-size: .86rem; margin-top: .35rem; }}
        [data-testid="stVerticalBlockBorderWrapper"]:has([class*="st-key-message-"]) {{
          background: transparent !important;
          border: 0 !important;
          box-shadow: none !important;
        }}
        [class*="st-key-message-"] {{
          width: fit-content;
          max-width: min(78%, 620px);
          margin: .45rem 0;
          padding: .55rem .8rem;
          border-radius: 15px;
          background: #17243A;
          border: 1px solid rgba(203,213,225,.13);
          box-shadow: 0 6px 16px rgba(0,0,0,.16);
          color: #F8FAFC !important;
          transition: transform .16s ease, box-shadow .16s ease;
        }}
        [class*="st-key-message-"]:hover {{
          transform: translateY(-2px);
          box-shadow: 0 9px 20px rgba(0,0,0,.24);
        }}
        .chat-message-row {{ display: flex; width: 100%; }}
        .chat-message-mine {{ justify-content: flex-end; }}
        .chat-message-theirs {{ justify-content: flex-start; }}
        .chat-message-meta {{
          color: #B9C7D9 !important;
          font-size: .68rem;
          font-weight: 750;
          margin-bottom: .25rem;
        }}
        .chat-composer-label {{
          color: #C7D3E4 !important;
          font-size: .68rem;
          font-weight: 850;
          letter-spacing: .15em;
          margin: .85rem 0 .4rem;
        }}
        [data-testid="stTextInput"] input[aria-label="Message"] {{
          min-height: 47px;
        }}
        @media (max-width: 700px) {{
          .chat-contact-private {{ display: none; }}
          .chat-contact-bar {{ padding: .7rem; }}
          [class*="st-key-message-"] {{ max-width: 92%; }}
          .chat-empty-state {{ min-height: 220px; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
          [class*="st-key-message-"] {{ transition: none !important; }}
        }}

        /* Workspace brand and raised 3D navigation */
        .st-key-workspace-brand {{
          padding: 1.05rem .9rem .85rem;
          margin: .25rem 0 1.1rem;
          border-radius: 18px;
          background: linear-gradient(145deg, rgba(255,255,255,.12), rgba(9,16,31,.40));
          border: 1px solid rgba(255,255,255,.15);
          box-shadow: 0 12px 26px rgba(0,0,0,.24),
                      inset 0 1px 0 rgba(255,255,255,.12);
        }}
        .workspace-logo {{
          display: flex;
          align-items: center;
          gap: .65rem;
          color: #FFFFFF !important;
          font-size: 1.35rem;
          font-weight: 900;
          letter-spacing: .035em;
        }}
        .workspace-logo-mark {{
          display: inline-grid;
          place-items: center;
          width: 35px;
          height: 35px;
          border-radius: 12px;
          color: #FFFFFF !important;
          background: linear-gradient(135deg, var(--ct-start), var(--ct-end));
          box-shadow: 0 5px 15px rgba(var(--ct-accent-rgb),.35);
          font-size: 1.45rem;
        }}
        .workspace-tagline {{
          color: #D3DEEF !important;
          font-size: .66rem;
          font-weight: 800;
          letter-spacing: .14em;
          margin: .55rem 0 .9rem 2.85rem;
        }}
        .workspace-user {{
          display: inline-block;
          color: #FFFFFF !important;
          font-size: .88rem;
          font-weight: 750;
          padding: .48rem .72rem;
          border-radius: 10px;
          background: rgba(4,12,25,.38);
          border: 1px solid rgba(255,255,255,.12);
        }}
        .workspace-section-label {{
          color: #C7D2E3 !important;
          font-size: .70rem;
          font-weight: 850;
          letter-spacing: .16em;
          margin: .25rem .5rem .35rem;
        }}
        .st-key-workspace-nav {{
          padding: .35rem;
          border-radius: 18px;
          background: rgba(5,12,25,.25);
          border: 1px solid rgba(255,255,255,.08);
        }}
        .st-key-workspace-nav [data-testid="stRadio"] > label {{
          display: none !important;
        }}
        .st-key-workspace-nav [role="radiogroup"] {{
          gap: .48rem !important;
        }}
        .st-key-workspace-nav [role="radiogroup"] > label {{
          display: flex !important;
          align-items: center !important;
          min-height: 48px !important;
          padding: .15rem .8rem !important;
          margin: 0 !important;
          border-radius: 13px !important;
          background: linear-gradient(145deg, rgba(255,255,255,.095), rgba(7,15,29,.42)) !important;
          border: 1px solid rgba(255,255,255,.11) !important;
          box-shadow: 0 5px 0 rgba(0,0,0,.16), 0 8px 15px rgba(0,0,0,.15),
                      inset 0 1px 0 rgba(255,255,255,.08) !important;
          transition: transform .18s ease, box-shadow .18s ease,
                      background .18s ease, border-color .18s ease !important;
          cursor: pointer !important;
        }}
        .st-key-workspace-nav [role="radiogroup"] > label:hover {{
          transform: translateY(-3px) !important;
          border-color: rgba(var(--ct-accent-rgb),.65) !important;
          box-shadow: 0 8px 0 rgba(0,0,0,.12), 0 12px 24px rgba(var(--ct-accent-rgb),.18) !important;
        }}
        .st-key-workspace-nav [role="radiogroup"] > label:has([role="radio"][aria-checked="true"]) {{
          background: linear-gradient(115deg, var(--ct-start), var(--ct-end)) !important;
          border-color: rgba(255,255,255,.36) !important;
          box-shadow: 0 5px 0 rgba(0,0,0,.20),
                      0 10px 24px rgba(var(--ct-accent-rgb),.28),
                      inset 0 1px 0 rgba(255,255,255,.22) !important;
          transform: translateY(-1px);
        }}
        .st-key-workspace-nav [role="radiogroup"] > label p,
        .st-key-workspace-nav [role="radiogroup"] > label span {{
          color: #F8FAFC !important;
          font-weight: 750 !important;
          font-size: .96rem !important;
        }}
        .st-key-workspace-nav [role="radiogroup"] [role="radio"] {{
          border-color: rgba(255,255,255,.58) !important;
        }}
        .st-key-workspace-nav [role="radiogroup"] > label:has([role="radio"][aria-checked="true"]) [role="radio"] {{
          background: #FFFFFF !important;
          border-color: #FFFFFF !important;
        }}
        .workspace-sidebar-spacer {{ height: .7rem; }}
        [data-testid="stSidebar"] [data-testid="stSelectbox"] label {{
          color: #DCE6F4 !important;
          font-size: .78rem !important;
          font-weight: 750 !important;
        }}
        [data-testid="stSidebar"] [data-testid="stButton"] button {{
          min-height: 45px;
          background: linear-gradient(110deg, var(--ct-start), var(--ct-end)) !important;
          border-radius: 13px !important;
          box-shadow: 0 8px 20px rgba(var(--ct-accent-rgb),.22) !important;
        }}
        @media (prefers-reduced-motion: reduce) {{
          .st-key-workspace-nav [role="radiogroup"] > label {{
            transition: none !important;
          }}
        }}

        /* Tabs, radios, checkboxes, select labels */
        [data-testid="stTabs"] button {{ color: var(--ct-muted) !important; }}
        [data-testid="stTabs"] button[aria-selected="true"] {{
          color: #FFFFFF !important; border-bottom-color: var(--ct-accent) !important;
        }}
        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label,
        [data-testid="stSelectbox"] label {{ color: var(--ct-text) !important; }}
        [data-testid="stCode"] {{ background: #0C1628 !important; border-radius: 10px; }}

        @media (max-width: 700px) {{
          [data-testid="stMainBlockContainer"] {{ padding: 1rem .8rem 2rem; }}
          [data-testid="stMetric"] {{ padding: 11px !important; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
          *, *::before, *::after {{
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: .01ms !important;
            scroll-behavior: auto !important;
          }}
        }}

        /* Step 5: Home, Contacts and Profile surfaces */
        .page-hero {{
          position: relative; overflow: hidden; isolation: isolate;
          padding: 2rem 2.1rem; margin: .2rem 0 1.8rem;
          border: 1px solid rgba(255,255,255,.18); border-radius: 24px;
          background: linear-gradient(115deg, rgba({accent_rgb},.18), rgba(17,27,45,.94) 58%, rgba({accent_rgb},.10));
          box-shadow: 0 18px 48px rgba(0,0,0,.28), inset 0 1px 0 rgba(255,255,255,.12);
        }}
        .page-hero h1 {{ position: relative; z-index: 2; margin: .35rem 0 .25rem; font-size: clamp(2rem,4vw,3rem); font-weight: 850; letter-spacing: -.045em; }}
        .page-hero p {{ position: relative; z-index: 2; color: #D3DEEC !important; margin: 0; font-size: 1rem; }}
        .page-eyebrow, .section-kicker {{ color: var(--ct-accent) !important; font-size: .72rem; font-weight: 850; letter-spacing: .17em; }}
        .section-kicker {{ margin: 1.35rem 0 .65rem; }}
        .hero-orb {{ position: absolute; z-index: -1; border-radius: 50%; filter: blur(1px); pointer-events: none; }}
        .hero-orb-one {{ width: 230px; height: 230px; right: 8%; top: -110px; background: radial-gradient(circle, rgba({accent_rgb},.36), transparent 68%); }}
        .hero-orb-two {{ width: 180px; height: 180px; right: 24%; bottom: -120px; background: radial-gradient(circle, rgba(255,255,255,.13), transparent 70%); }}
        .home-step {{ display: flex; align-items: center; gap: .9rem; padding: .85rem 0; border-top: 1px solid rgba(255,255,255,.09); }}
        .home-step > span {{ display: grid; place-items: center; flex: 0 0 38px; height: 38px; border-radius: 12px; background: linear-gradient(135deg,var(--ct-start),var(--ct-end)); font-weight: 850; color: white; box-shadow: 0 7px 16px rgba({accent_rgb},.2); }}
        .home-step b {{ display: block; color: #F8FAFC; }}
        .home-step small {{ display: block; color: #BFCBDD; margin-top: .15rem; }}
        .contact-avatar-small, .contact-avatar {{ display: grid; place-items: center; border-radius: 16px; background: linear-gradient(135deg,var(--ct-start),var(--ct-end)); color: white; font-weight: 900; box-shadow: 0 8px 20px rgba({accent_rgb},.2); }}
        .contact-avatar-small {{ width: 42px; height: 42px; margin-bottom: .65rem; }}
        .contact-avatar {{ width: 48px; height: 48px; flex: 0 0 48px; font-size: 1.2rem; }}
        .contact-card-name {{ color: #F8FAFC; font-size: 1rem; font-weight: 800; }}
        .contact-card-id {{ color: #BFCBDD; font-size: .78rem; margin-top: .18rem; }}
        .contact-list-card {{ display: flex; align-items: center; gap: .85rem; min-width: 0; }}
        .contact-list-details {{ min-width: 0; flex: 1; }}
        .contact-connected {{ color: #86EFAC; font-size: .62rem; font-weight: 850; letter-spacing: .12em; white-space: nowrap; }}
        .profile-hero {{ text-align: center; }}
        .profile-hero-avatar {{ position: relative; z-index: 2; display: grid; place-items: center; width: 76px; height: 76px; margin: .8rem auto .7rem; border-radius: 25px; background: linear-gradient(135deg,var(--ct-start),var(--ct-end)); color: white; font-size: 2rem; font-weight: 900; box-shadow: 0 12px 28px rgba({accent_rgb},.3), inset 0 1px 0 rgba(255,255,255,.28); }}
        .profile-detail-label {{ color: #AFC0D5; font-size: .68rem; font-weight: 850; letter-spacing: .15em; margin-top: .8rem; }}
        .profile-detail-value {{ color: #F8FAFC; font-size: 1.25rem; font-weight: 800; margin-top: .25rem; }}
        [data-testid="stImage"] img {{ border-radius: 14px; }}
        @media (max-width: 700px) {{ .page-hero {{ padding: 1.4rem; border-radius: 18px; }} .contact-connected {{ display: none; }} }}

        /* Contrast patch: Streamlit/BaseWeb select controls (sidebar theme picker included). */
        [data-testid="stSelectbox"] [data-baseweb="select"],
        [data-testid="stMultiSelect"] [data-baseweb="select"],
        [data-testid="stSelectbox"] [data-baseweb="select"] > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div > div {{
          background: #0C1628 !important;
          background-color: #0C1628 !important;
          color: #F8FAFC !important;
          -webkit-text-fill-color: #F8FAFC !important;
          border-color: rgba(203,213,225,.42) !important;
          box-shadow: none !important;
        }}
        [data-testid="stSelectbox"] [data-baseweb="select"] *,
        [data-testid="stMultiSelect"] [data-baseweb="select"] * {{
          color: #F8FAFC !important;
          -webkit-text-fill-color: #F8FAFC !important;
          opacity: 1 !important;
        }}
        [data-testid="stSelectbox"] [data-baseweb="select"] svg,
        [data-testid="stMultiSelect"] [data-baseweb="select"] svg {{
          fill: #F8FAFC !important;
          color: #F8FAFC !important;
        }}
        [data-testid="stSelectbox"] [role="combobox"],
        [data-testid="stMultiSelect"] [role="combobox"] {{
          background: #0C1628 !important;
          color: #F8FAFC !important;
        }}

        /* Status messages and confirmation copy: readable on every theme. */
        [data-testid="stAlert"],
        [data-testid="stNotification"],
        [data-testid="stToast"],
        [data-baseweb="notification"],
        [role="alert"],
        [role="status"] {{
          background: #142238 !important;
          background-color: #142238 !important;
          color: #F8FAFC !important;
          border: 1px solid rgba(203,213,225,.32) !important;
          border-radius: 12px !important;
        }}
        [data-testid="stAlert"] *,
        [data-testid="stNotification"] *,
        [data-testid="stToast"] *,
        [data-baseweb="notification"] *,
        [role="alert"] *,
        [role="status"] * {{
          color: #F8FAFC !important;
          -webkit-text-fill-color: #F8FAFC !important;
          opacity: 1 !important;
        }}

        /* Avoid pale/white empty surfaces inside chat history and composer areas. */
        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stChatMessage"],
        [data-testid="stChatInput"],
        [data-testid="stTextInput"] > div,
        [data-testid="stTextArea"] > div {{
          background-color: rgba(17,27,45,.94) !important;
          color: #F8FAFC !important;
        }}
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea {{
          background-color: #0C1628 !important;
          color: #F8FAFC !important;
          -webkit-text-fill-color: #F8FAFC !important;
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )
