import streamlit as st

# ---------------- SESSION INIT ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "lang" not in st.session_state:
    st.session_state.lang = "en"

# ---------------- LANGUAGE MAP ----------------
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Bengali": "bn",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Punjabi": "pa",
    "Odia": "or",
    "Urdu": "ur",
    "Assamese": "as"
}

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Finora", layout="wide")

st.title("💼 Finora - Personal Finance Manager")

# ---------------- LOGIN ----------------
if not st.session_state.logged_in:

    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username and password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Please enter valid credentials")

# ---------------- AFTER LOGIN ----------------
else:
    st.success(f"Welcome, {st.session_state.username}")

    # ---------- LANGUAGE SELECT ----------
    selected_lang = st.selectbox(
        "Select Language",
        list(LANGUAGES.keys()),
        index=list(LANGUAGES.values()).index(st.session_state.lang)
        if st.session_state.lang in LANGUAGES.values() else 0
    )

    st.session_state.lang = LANGUAGES[selected_lang]

    st.info("Use the sidebar to access financial tools")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()