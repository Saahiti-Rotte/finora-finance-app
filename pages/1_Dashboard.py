import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- SESSION SAFETY ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "lang" not in st.session_state:
    st.session_state.lang = "en"

if "finance_data" not in st.session_state:
    st.session_state.finance_data = []

if not st.session_state.logged_in:
    st.warning("🔒 Please log in from the Home page.")
    st.stop()

lang = st.session_state.lang

# ---------------- TRANSLATIONS ----------------
TEXT = {
    "en": {"title": "Financial Dashboard", "income": "Total Income", "expense": "Total Expenses", "savings": "Net Savings", "no_data": "No data available", "currency": "₹"},
    "hi": {"title": "वित्तीय डैशबोर्ड", "income": "कुल आय", "expense": "कुल खर्च", "savings": "शुद्ध बचत", "no_data": "कोई डेटा उपलब्ध नहीं", "currency": "₹"},
    "te": {"title": "ఫైనాన్షియల్ డ్యాష్‌బోర్డ్", "income": "మొత్తం ఆదాయం", "expense": "మొత్తం ఖర్చులు", "savings": "నికర పొదుపు", "no_data": "డేటా లేదు", "currency": "₹"},
    "ta": {"title": "நிதி டாஷ்போர்டு", "income": "மொத்த வருமானம்", "expense": "மொத்த செலவுகள்", "savings": "நிகர சேமிப்பு", "no_data": "தரவு இல்லை", "currency": "₹"},
    "bn": {"title": "আর্থিক ড্যাশবোর্ড", "income": "মোট আয়", "expense": "মোট খরচ", "savings": "নিট সঞ্চয়", "no_data": "কোন ডেটা নেই", "currency": "₹"},
    "mr": {"title": "आर्थिक डॅशबोर्ड", "income": "एकूण उत्पन्न", "expense": "एकूण खर्च", "savings": "निव्वळ बचत", "no_data": "डेटा उपलब्ध नाही", "currency": "₹"},
    "gu": {"title": "નાણાકીય ડેશબોર્ડ", "income": "કુલ આવક", "expense": "કુલ ખર્ચ", "savings": "ચોખ્ખી બચત", "no_data": "ડેટા ઉપલબ્ધ નથી", "currency": "₹"},
    "kn": {"title": "ಹಣಕಾಸು ಡ್ಯಾಶ್‌ಬೋರ್ಡ್", "income": "ಒಟ್ಟು ಆದಾಯ", "expense": "ಒಟ್ಟು ವೆಚ್ಚ", "savings": "ನಿವ್ವಳ ಉಳಿತಾಯ", "no_data": "ಡೇಟಾ ಲಭ್ಯವಿಲ್ಲ", "currency": "₹"},
    "ml": {"title": "ധനകാര്യ ഡാഷ്ബോർഡ്", "income": "മൊത്തം വരുമാനം", "expense": "മൊത്തം ചെലവ്", "savings": "നികുതി ശേഷിച്ച സംരക്ഷണം", "no_data": "ഡാറ്റ ലഭ്യമല്ല", "currency": "₹"},
    "pa": {"title": "ਵਿੱਤੀ ਡੈਸ਼ਬੋਰਡ", "income": "ਕੁੱਲ ਆਮਦਨ", "expense": "ਕੁੱਲ ਖਰਚ", "savings": "ਸ਼ੁੱਧ ਬਚਤ", "no_data": "ਡੇਟਾ ਨਹੀਂ", "currency": "₹"},
    "or": {"title": "ଆର୍ଥିକ ଡ୍ୟାଶବୋର୍ଡ", "income": "ମୋଟ ଆୟ", "expense": "ମୋଟ ଖର୍ଚ୍ଚ", "savings": "ନିଟ୍ ସଞ୍ଚୟ", "no_data": "ଡାଟା ନାହିଁ", "currency": "₹"},
    "ur": {"title": "مالیاتی ڈیش بورڈ", "income": "کل آمدنی", "expense": "کل اخراجات", "savings": "خالص بچت", "no_data": "ڈیٹا نہیں", "currency": "₹"},
    "as": {"title": "আৰ্থিক ডেশ্ববৰ্ড", "income": "মুঠ আয়", "expense": "মুঠ খৰচ", "savings": "নিট সঞ্চয়", "no_data": "ডাটা নাই", "currency": "₹"}
}

text = TEXT.get(lang, TEXT["en"])

# ---------------- UI ----------------
st.title(f"📊 {text['title']}")

# ---------------- LOAD DATA ----------------
data = pd.DataFrame(st.session_state.finance_data)

# ---------------- EMPTY STATE ----------------
if data.empty:
    st.warning(text["no_data"])

    st.info("👉 Add income/expenses from other tools to see dashboard insights.")

# ---------------- MAIN DASHBOARD ----------------
else:
    income = data[data["Category"] == "Income"]["Amount"].sum()
    expense = data[data["Category"] == "Expenses"]["Amount"].sum()
    savings = income - expense

    c1, c2, c3 = st.columns(3)

    c1.metric(text["income"], f"{text['currency']}{income}")
    c2.metric(text["expense"], f"{text['currency']}{expense}")
    c3.metric(text["savings"], f"{text['currency']}{savings}")

    fig = px.pie(data, values="Amount", names="Category")
    st.plotly_chart(fig, use_container_width=True)