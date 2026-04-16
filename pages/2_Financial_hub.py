import streamlit as st
from datetime import date

# Multilingual support
LANGUAGES = {
    "English": {
        "login_warning": "🔒 Please log in from the Home page.",
        "title": "🏦 Financial Hub",
        "add_income": "📥 Add Income",
        "add_expense": "📤 Add Expense",
        "source": "Source",
        "category": "Category",
        "amount": "Amount (₹)",
        "date": "Date",
        "add_button": "Add",
        "income_added": "✅ Income added successfully!",
        "expense_added": "✅ Expense added successfully!",
        "income_overview": "📊 Income Overview",
        "expense_overview": "📉 Expense Overview",
        "no_income": "No income entries yet.",
        "no_expenses": "No expense entries yet.",
        "language": "Language",
        "total": "Total",
        "recent": "Recent Transactions"
    },
    "हिंदी": {
        "login_warning": "🔒 कृपया होम पेज से लॉग इन करें।",
        "title": "🏦 वित्तीय केंद्र",
        "add_income": "📥 आय जोड़ें",
        "add_expense": "📤 व्यय जोड़ें",
        "source": "स्रोत",
        "category": "श्रेणी",
        "amount": "राशि (₹)",
        "date": "तारीख",
        "add_button": "जोड़ें",
        "income_added": "✅ आय सफलतापूर्वक जोड़ी गई!",
        "expense_added": "✅ व्यय सफलतापूर्वक जोड़ा गया!",
        "income_overview": "📊 आय विवरण",
        "expense_overview": "📉 व्यय विवरण",
        "no_income": "अभी तक कोई आय प्रविष्टि नहीं।",
        "no_expenses": "अभी तक कोई व्यय प्रविष्टि नहीं।",
        "language": "भाषा",
        "total": "कुल",
        "recent": "हाल के लेन-देन"
    },
    "తెలుగు": {
        "login_warning": "🔒 దయచేసి హోమ్ పేజీ నుండి లాగిన్ అవ్వండి।",
        "title": "🏦 ఆర్థిక కేంద్రం",
        "add_income": "📥 ఆదాయం జోడించండి",
        "add_expense": "📤 ఖర్చు జోడించండి",
        "source": "మూలం",
        "category": "వర్గం",
        "amount": "మొత్తం (₹)",
        "date": "తేదీ",
        "add_button": "జోడించండి",
        "income_added": "✅ ఆదాయం విజయవంతంగా జోడించబడింది!",
        "expense_added": "✅ ఖర్చు విజయవంతంగా జోడించబడింది!",
        "income_overview": "📊 ఆదాయ వివరాలు",
        "expense_overview": "📉 ఖర్చు వివరాలు",
        "no_income": "ఇంకా ఆదాయ ఎంట్రీలు లేవు.",
        "no_expenses": "ఇంకా ఖర్చు ఎంట్రీలు లేవు.",
        "language": "భాష",
        "total": "మొత్తం",
        "recent": "ఇటీవలి లావాదేవీలు"
    }
}

# Initialize session state
if 'selected_language' not in st.session_state:
    st.session_state.selected_language = "English"

if 'user_data' not in st.session_state:
    st.session_state.user_data = {"income": [], "expenses": []}

# Language selector
with st.sidebar:
    lang_keys = list(LANGUAGES.keys())
    current_idx = lang_keys.index(st.session_state.selected_language)
    selected_lang = st.selectbox("🌐 Language", lang_keys, index=current_idx)
    
    if selected_lang != st.session_state.selected_language:
        st.session_state.selected_language = selected_lang
        st.rerun()

# Get translations
t = LANGUAGES[st.session_state.selected_language]

# Authentication check
if not st.session_state.get("logged_in", False):
    st.warning(t["login_warning"])
    st.stop()

# Main UI
st.title(t["title"])

# Quick stats
if st.session_state.user_data["income"] or st.session_state.user_data["expenses"]:
    col1, col2, col3 = st.columns(3)
    
    total_income = sum(item["Amount"] for item in st.session_state.user_data["income"])
    total_expense = sum(item["Amount"] for item in st.session_state.user_data["expenses"])
    
    with col1:
        st.metric("💰 Income", f"₹{total_income:,.0f}")
    with col2:
        st.metric("💸 Expenses", f"₹{total_expense:,.0f}")
    with col3:
        st.metric("📊 Balance", f"₹{total_income - total_expense:,.0f}")

# Input sections
col1, col2 = st.columns(2)

with col1:
    with st.expander(t["add_income"], expanded=True):
        with st.form("income_form", clear_on_submit=True):
            source = st.text_input(t["source"], placeholder="Salary, Business, etc.")
            amount = st.number_input(t["amount"], min_value=0.0, step=100.0)
            txn_date = st.date_input(t["date"], value=date.today())
            
            if st.form_submit_button(t["add_button"], type="primary"):
                if source and amount > 0:
                    st.session_state.user_data["income"].append({
                        "Source": source,
                        "Amount": amount,
                        "Date": str(txn_date)
                    })
                    st.success(t["income_added"])
                    st.rerun()
                else:
                    st.error("Please fill all fields with valid data.")

with col2:
    with st.expander(t["add_expense"], expanded=True):
        with st.form("expense_form", clear_on_submit=True):
            category = st.text_input(t["category"], placeholder="Food, Transport, etc.")
            amount = st.number_input(t["amount"], min_value=0.0, step=100.0)
            txn_date = st.date_input(t["date"], value=date.today())
            
            if st.form_submit_button(t["add_button"], type="primary"):
                if category and amount > 0:
                    st.session_state.user_data["expenses"].append({
                        "Category": category,
                        "Amount": amount,
                        "Date": str(txn_date)
                    })
                    st.success(t["expense_added"])
                    st.rerun()
                else:
                    st.error("Please fill all fields with valid data.")

# Data overview
st.subheader(t["recent"])

tab1, tab2 = st.tabs([t["income_overview"], t["expense_overview"]])

with tab1:
    if st.session_state.user_data["income"]:
        st.dataframe(
            st.session_state.user_data["income"],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(t["no_income"])

with tab2:
    if st.session_state.user_data["expenses"]:
        st.dataframe(
            st.session_state.user_data["expenses"],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(t["no_expenses"])