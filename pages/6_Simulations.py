import streamlit as st
import pandas as pd
import numpy as np
import math

# Language translations
TRANSLATIONS = {
    "en": {
        "title": "🧮 Financial Simulations",
        "login_warning": "Please log in from the Home page.",
        "savings_growth": "📈 Savings Growth",
        "debt_payoff": "💳 Debt Payoff",
        "budget_planner": "🧾 Budget Planner",
        "compound_savings": "📈 Compound Savings Simulator",
        "monthly_savings": "Monthly Savings (INR)",
        "interest_rate": "Expected Annual Interest Rate (%)",
        "investment_duration": "Investment Duration (Years)",
        "simulate_savings": "Simulate Savings",
        "debt_repayment": "💳 Debt Repayment Simulator",
        "outstanding_principal": "Outstanding Principal (INR)",
        "annual_interest_rate": "Annual Interest Rate (%)",
        "min_monthly_payment": "Minimum Monthly Payment",
        "extra_monthly_payment": "Extra Monthly Payment (Optional)",
        "simulate_debt": "Simulate Debt Payoff",
        "loan_paid_off": "Loan paid off in {} months. Total interest paid: ₹{:,.2f}",
        "invalid_input": "Invalid input or loan not repayable with given parameters.",
        "budget_planner_title": "🧾 Budget Planner",
        "monthly_income": "Monthly Income (INR)",
        "lifestyle_preference": "Lifestyle Preference",
        "generate_budget": "Generate Budget Plan",
        "frugal": "Frugal",
        "moderate": "Moderate",
        "liberal": "Liberal",
        "language": "Language",
        "year": "Year",
        "amount": "Amount",
        "month": "Month",
        "remaining_balance": "Remaining Balance",
        "interest_paid": "Interest Paid",
        "principal_paid": "Principal Paid"
    },
    "hi": {
        "title": "🧮 वित्तीय सिमुलेशन",
        "login_warning": "कृपया होम पेज से लॉग इन करें।",
        "savings_growth": "📈 बचत वृद्धि",
        "debt_payoff": "💳 कर्ज़ चुकाना",
        "budget_planner": "🧾 बजट योजनाकार",
        "compound_savings": "📈 चक्रवृद्धि बचत सिमुलेटर",
        "monthly_savings": "मासिक बचत (INR)",
        "interest_rate": "अपेक्षित वार्षिक ब्याज दर (%)",
        "investment_duration": "निवेश अवधि (वर्ष)",
        "simulate_savings": "बचत सिमुलेट करें",
        "debt_repayment": "💳 कर्ज़ चुकाने का सिमुलेटर",
        "outstanding_principal": "बकाया मूलधन (INR)",
        "annual_interest_rate": "वार्षिक ब्याज दर (%)",
        "min_monthly_payment": "न्यूनतम मासिक भुगतान",
        "extra_monthly_payment": "अतिरिक्त मासिक भुगतान (वैकल्पिक)",
        "simulate_debt": "कर्ज़ चुकाने का सिमुलेशन",
        "loan_paid_off": "ऋण {} महीनों में चुका दिया गया। कुल ब्याज: ₹{:,.2f}",
        "invalid_input": "गलत इनपुट या दिए गए मापदंडों के साथ ऋण चुकाने योग्य नहीं।",
        "budget_planner_title": "🧾 बजट योजनाकार",
        "monthly_income": "मासिक आय (INR)",
        "lifestyle_preference": "जीवनशैली प्राथमिकता",
        "generate_budget": "बजट योजना बनाएं",
        "frugal": "मितव्ययी",
        "moderate": "मध्यम",
        "liberal": "उदार",
        "language": "भाषा",
        "year": "वर्ष",
        "amount": "राशि",
        "month": "महीना",
        "remaining_balance": "शेष राशि",
        "interest_paid": "ब्याज भुगतान",
        "principal_paid": "मूलधन भुगतान"
    },
    "ta": {
        "title": "🧮 நிதி உருவகங்கள்",
        "login_warning": "முகப்பு பக்கத்தில் இருந்து உள்நுழையவும்.",
        "savings_growth": "📈 சேமிப்பு வளர்ச்சி",
        "debt_payoff": "💳 கடன் அடைப்பு",
        "budget_planner": "🧾 வரவு செலவுத் திட்டமிடல்",
        "compound_savings": "📈 கூட்டு வட்டி சேமிப்பு உருவகம்",
        "monthly_savings": "மாதாந்தர சேமிப்பு (INR)",
        "interest_rate": "எதிர்பார்க்கப்படும் வருடாந்த வட்டி விகிதம் (%)",
        "investment_duration": "முதலீட்டு காலம் (ஆண்டுகள்)",
        "simulate_savings": "சேமிப்பு உருவகம்",
        "debt_repayment": "💳 கடன் திருப்பிச் செலுத்தல் உருவகம்",
        "outstanding_principal": "நிலுவையில் உள்ள முதன்மை (INR)",
        "annual_interest_rate": "வருடாந்த வட்டி விகிதம் (%)",
        "min_monthly_payment": "குறைந்தபட்ச மாதாந்தர செலுத்தல்",
        "extra_monthly_payment": "கூடுதல் மாதாந்தர செலுத்தல் (விருப்பம்)",
        "simulate_debt": "கடன் அடைப்பு உருவகம்",
        "loan_paid_off": "கடன் {} மாதங்களில் அடைக்கப்பட்டது. மொத்த வட்டி: ₹{:,.2f}",
        "invalid_input": "தவறான உள்ளீடு அல்லது கொடுக்கப்பட்ட அளவுருக்களுடன் கடன் அடைக்க முடியாது.",
        "budget_planner_title": "🧾 வரவு செலவுத் திட்டமிடல்",
        "monthly_income": "மாதாந்தர வருமானம் (INR)",
        "lifestyle_preference": "வாழ்க்கை முறை விருப்பம்",
        "generate_budget": "வரவு செலவுத் திட்டம் உருவாக்கு",
        "frugal": "சிக்கனம்",
        "moderate": "மிதமான",
        "liberal": "தாராளமான",
        "language": "மொழி",
        "year": "ஆண்டு",
        "amount": "தொகை",
        "month": "மாதம்",
        "remaining_balance": "எஞ்சிய இருப்பு",
        "interest_paid": "வட்டி செலுத்தல்",
        "principal_paid": "முதன்மை செலுத்தல்"
    },
    "te": {
        "title": "🧮 ఆర్థిక అనుకరణలు",
        "login_warning": "దయచేసి హోమ్ పేజీ నుండి లాగిన్ అవండి.",
        "savings_growth": "📈 పొదుపు వృద్ధి",
        "debt_payoff": "💳 రుణ చెల్లింపు",
        "budget_planner": "🧾 బడ్జెట్ ప్లానర్",
        "compound_savings": "📈 కాంపౌండ్ సేవింగ్స్ సిమ్యులేటర్",
        "monthly_savings": "నెలవారీ పొదుపు (INR)",
        "interest_rate": "ఆశించిన వార్షిక వడ్డీ రేటు (%)",
        "investment_duration": "పెట్టుబడి వ్యవధి (సంవత్సరాలు)",
        "simulate_savings": "పొదుపు అనుకరణ",
        "debt_repayment": "💳 రుణ తిరిగి చెల్లింపు సిమ్యులేటర్",
        "outstanding_principal": "బకాయి మూలధనం (INR)",
        "annual_interest_rate": "వార్షిక వడ్డీ రేటు (%)",
        "min_monthly_payment": "కనీస నెలవారీ చెల్లింపు",
        "extra_monthly_payment": "అదనపు నెలవారీ చెల్లింపు (ఐచ్ఛికం)",
        "simulate_debt": "రుణ చెల్లింపు అనుకరణ",
        "loan_paid_off": "రుణం {} నెలల్లో చెల్లించబడింది. మొత్తం వడ్డీ: ₹{:,.2f}",
        "invalid_input": "తప్పుడు ఇన్‌పుట్ లేదా ఇచ్చిన పరామితులతో రుణం చెల్లించలేము.",
        "budget_planner_title": "🧾 బడ్జెట్ ప్లానర్",
        "monthly_income": "నెలవారీ ఆదాయం (INR)",
        "lifestyle_preference": "జీవనశైలి ప్రాధాన్యత",
        "generate_budget": "బడ్జెట్ ప్లాన్ రూపొందించండి",
        "frugal": "పొదుపు",
        "moderate": "మధ్యస్థం",
        "liberal": "ఉదారం",
        "language": "భాష",
        "year": "సంవత్సరం",
        "amount": "మొత్తం",
        "month": "నెల",
        "remaining_balance": "మిగిలిన బ్యాలెన్స్",
        "interest_paid": "వడ్డీ చెల్లింపు",
        "principal_paid": "మూలధన చెల్లింపు"
    },
    "bn": {
        "title": "🧮 আর্থিক সিমুলেশন",
        "login_warning": "দয়া করে হোম পেজ থেকে লগ ইন করুন।",
        "savings_growth": "📈 সঞ্চয় বৃদ্ধি",
        "debt_payoff": "💳 ঋণ পরিশোধ",
        "budget_planner": "🧾 বাজেট পরিকল্পনাকারী",
        "compound_savings": "📈 চক্রবৃদ্ধি সঞ্চয় সিমুলেটর",
        "monthly_savings": "মাসিক সঞ্চয় (INR)",
        "interest_rate": "প্রত্যাশিত বার্ষিক সুদের হার (%)",
        "investment_duration": "বিনিয়োগের সময়কাল (বছর)",
        "simulate_savings": "সঞ্চয় সিমুলেট করুন",
        "debt_repayment": "💳 ঋণ পরিশোধ সিমুলেটর",
        "outstanding_principal": "বকেয়া মূলধন (INR)",
        "annual_interest_rate": "বার্ষিক সুদের হার (%)",
        "min_monthly_payment": "সর্বনিম্ন মাসিক পেমেন্ট",
        "extra_monthly_payment": "অতিরিক্ত মাসিক পেমেন্ট (ঐচ্ছিক)",
        "simulate_debt": "ঋণ পরিশোধ সিমুলেট করুন",
        "loan_paid_off": "ঋণ {} মাসে পরিশোধ করা হয়েছে। মোট সুদ: ₹{:,.2f}",
        "invalid_input": "ভুল ইনপুট বা প্রদত্ত পরামিতিগুলির সাথে ঋণ পরিশোধযোগ্য নয়।",
        "budget_planner_title": "🧾 বাজেট পরিকল্পনাকারী",
        "monthly_income": "মাসিক আয় (INR)",
        "lifestyle_preference": "জীবনযাত্রার পছন্দ",
        "generate_budget": "বাজেট পরিকল্পনা তৈরি করুন",
        "frugal": "মিতব্যয়ী",
        "moderate": "মধ্যম",
        "liberal": "উদার",
        "language": "ভাষা",
        "year": "বছর",
        "amount": "পরিমাণ",
        "month": "মাস",
        "remaining_balance": "অবশিষ্ট ব্যালেন্স",
        "interest_paid": "সুদ পরিশোধ",
        "principal_paid": "মূলধন পরিশোধ"
    },
    "gu": {
        "title": "🧮 નાણાકીય સિમ્યુલેશન",
        "login_warning": "કૃપા કરીને હોમ પેજથી લૉગ ઇન કરો.",
        "savings_growth": "📈 બચતમાં વૃદ્ધિ",
        "debt_payoff": "💳 દેવું ચૂકવણી",
        "budget_planner": "🧾 બજેટ પ્લાનર",
        "compound_savings": "📈 ચક્રવૃદ્ધિ બચત સિમ્યુલેટર",
        "monthly_savings": "માસિક બચત (INR)",
        "interest_rate": "અપેક્ષિત વાર્ષિક વ્યાજ દર (%)",
        "investment_duration": "રોકાણ અવધિ (વર્ષ)",
        "simulate_savings": "બચત સિમ્યુલેટ કરો",
        "debt_repayment": "💳 દેવું ચૂકવણી સિમ્યુલેટર",
        "outstanding_principal": "બાકી મૂળ રકમ (INR)",
        "annual_interest_rate": "વાર્ષિક વ્યાજ દર (%)",
        "min_monthly_payment": "લઘુત્તમ માસિક ચુકવણી",
        "extra_monthly_payment": "વધારાની માસિક ચુકવણી (વૈકલ્પિક)",
        "simulate_debt": "દેવું ચૂકવણી સિમ્યુલેટ કરો",
        "loan_paid_off": "લોન {} મહિનામાં ચૂકવાયું. કુલ વ્યાજ: ₹{:,.2f}",
        "invalid_input": "ખોટા ઇનપુટ અથવા આપેલા પરિમાણો સાથે લોન ચૂકવી શકાતું નથી.",
        "budget_planner_title": "🧾 બજેટ પ્લાનર",
        "monthly_income": "માસિક આવક (INR)",
        "lifestyle_preference": "જીવનશૈલી પસંદગી",
        "generate_budget": "બજેટ પ્લાન બનાવો",
        "frugal": "કરકસરવાળી",
        "moderate": "મધ્યમ",
        "liberal": "ઉદાર",
        "language": "ભાષા",
        "year": "વર્ષ",
        "amount": "રકમ",
        "month": "મહિનો",
        "remaining_balance": "બાકી બેલેન્સ",
        "interest_paid": "વ્યાજ ચૂકવણી",
        "principal_paid": "મૂળ ચૂકવણી"
    }
}

def get_text(key, lang="en"):
    """Get translated text for given key and language"""
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, key)

def simulate_savings(monthly_savings, annual_rate, years):
    """Simulate compound savings growth"""
    monthly_rate = annual_rate / 100 / 12
    months = years * 12
    
    data = []
    for year in range(1, years + 1):
        month = year * 12
        if monthly_rate > 0:
            amount = monthly_savings * (((1 + monthly_rate) ** month - 1) / monthly_rate)
        else:
            amount = monthly_savings * month
        data.append({"Year": year, "Amount": amount})
    
    return pd.DataFrame(data)

def debt_payoff_simulator(principal, annual_rate, min_payment, extra_payment=0):
    """Simulate debt payoff"""
    if principal <= 0 or annual_rate < 0 or min_payment <= 0:
        return pd.DataFrame(), 0, 0
    
    monthly_rate = annual_rate / 100 / 12
    total_payment = min_payment + extra_payment
    
    if monthly_rate > 0 and total_payment <= principal * monthly_rate:
        return pd.DataFrame(), 0, 0  # Payment too low to cover interest
    
    balance = principal
    total_interest = 0
    month = 0
    data = []
    
    while balance > 0 and month < 600:  # Max 50 years
        month += 1
        
        if monthly_rate > 0:
            interest_payment = balance * monthly_rate
        else:
            interest_payment = 0
            
        principal_payment = min(total_payment - interest_payment, balance)
        
        if principal_payment <= 0:
            break
            
        balance -= principal_payment
        total_interest += interest_payment
        
        data.append({
            "Month": month,
            "Remaining Balance": max(0, balance),
            "Interest Paid": interest_payment,
            "Principal Paid": principal_payment
        })
        
        if balance <= 0:
            break
    
    return pd.DataFrame(data), month, total_interest

def budget_planner_simulator(income, lifestyle):
    """Generate budget plan based on income and lifestyle"""
    if lifestyle == "Frugal":
        multipliers = {
            "Housing": 0.25,
            "Food": 0.15,
            "Transportation": 0.10,
            "Entertainment": 0.05,
            "Savings": 0.30,
            "Others": 0.15
        }
    elif lifestyle == "Moderate":
        multipliers = {
            "Housing": 0.30,
            "Food": 0.20,
            "Transportation": 0.15,
            "Entertainment": 0.10,
            "Savings": 0.20,
            "Others": 0.05
        }
    else:  # Liberal
        multipliers = {
            "Housing": 0.35,
            "Food": 0.25,
            "Transportation": 0.20,
            "Entertainment": 0.15,
            "Savings": 0.05,
            "Others": 0.00
        }
    
    return {category: income * multiplier for category, multiplier in multipliers.items()}

# Initialize language in session state
if 'language' not in st.session_state:
    st.session_state.language = 'en'

# Language selector in sidebar
st.sidebar.header(get_text("language", st.session_state.language))
language_options = {
    "English": "en",
    "हिंदी": "hi",
    "தமிழ்": "ta",
    "తెలుగు": "te",
    "বাংলা": "bn",
    "ગુજરાતી": "gu"
}

selected_language = st.sidebar.selectbox(
    get_text("language", st.session_state.language),
    options=list(language_options.keys()),
    index=list(language_options.values()).index(st.session_state.language)
)

st.session_state.language = language_options[selected_language]
lang = st.session_state.language

# Check login (commented out for demo)
# if not st.session_state.get("logged_in"):
#     st.warning(get_text("login_warning", lang))
#     st.stop()

st.title(get_text("title", lang))

tabs = st.tabs([
    get_text("savings_growth", lang),
    get_text("debt_payoff", lang),
    get_text("budget_planner", lang)
])

with tabs[0]:
    st.subheader(get_text("compound_savings", lang))
    monthly = st.number_input(get_text("monthly_savings", lang), min_value=0.0)
    rate = st.number_input(get_text("interest_rate", lang), min_value=0.0)
    years = st.slider(get_text("investment_duration", lang), 1, 30, 10)
    
    if st.button(get_text("simulate_savings", lang)):
        df = simulate_savings(monthly, rate, years)
        # Translate column names
        df_display = df.copy()
        df_display.columns = [get_text("year", lang), get_text("amount", lang)]
        st.line_chart(df_display.set_index(get_text("year", lang)))

with tabs[1]:
    st.subheader(get_text("debt_repayment", lang))
    principal = st.number_input(get_text("outstanding_principal", lang), min_value=0.0)
    annual_rate = st.number_input(get_text("annual_interest_rate", lang), min_value=0.0)
    min_payment = st.number_input(get_text("min_monthly_payment", lang), min_value=0.0)
    extra = st.number_input(get_text("extra_monthly_payment", lang), min_value=0.0)
    
    if st.button(get_text("simulate_debt", lang)):
        df, months, interest = debt_payoff_simulator(principal, annual_rate, min_payment, extra)
        if not df.empty:
            st.success(get_text("loan_paid_off", lang).format(months, interest))
            # Translate column names
            df_display = df.copy()
            df_display.columns = [
                get_text("month", lang),
                get_text("remaining_balance", lang),
                get_text("interest_paid", lang),
                get_text("principal_paid", lang)
            ]
            st.dataframe(df_display)
        else:
            st.error(get_text("invalid_input", lang))

with tabs[2]:
    st.subheader(get_text("budget_planner_title", lang))
    income = st.number_input(get_text("monthly_income", lang), min_value=0.0)
    
    lifestyle_options = [
        get_text("frugal", lang),
        get_text("moderate", lang),
        get_text("liberal", lang)
    ]
    lifestyle_mapping = {
        get_text("frugal", lang): "Frugal",
        get_text("moderate", lang): "Moderate",
        get_text("liberal", lang): "Liberal"
    }
    
    lifestyle_display = st.selectbox(get_text("lifestyle_preference", lang), lifestyle_options)
    lifestyle = lifestyle_mapping[lifestyle_display]
    
    if st.button(get_text("generate_budget", lang)):
        plan = budget_planner_simulator(income, lifestyle)
        st.json(plan)