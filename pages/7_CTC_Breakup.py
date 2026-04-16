import streamlit as st

# ---------------- SESSION SAFETY ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "lang" not in st.session_state:
    st.session_state.lang = "en"

if not st.session_state.logged_in:
    st.warning("🔒 Please log in from the Home page.")
    st.stop()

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

# ---------------- TRANSLATIONS ----------------
TEXT = {
    "en": {"title": "CTC Calculator", "input": "Enter CTC (₹/year):", "basic": "Basic Pay", "hra": "HRA", "pf": "PF", "gratuity": "Gratuity", "special": "Special Allowance"},
    "hi": {"title": "सीटीसी कैलकुलेटर", "input": "सीटीसी दर्ज करें (₹/वर्ष):", "basic": "मूल वेतन", "hra": "एचआरए", "pf": "पीएफ", "gratuity": "ग्रेच्युटी", "special": "विशेष भत्ता"},
    "te": {"title": "సిటిసి కాల్క్యులేటర్", "input": "సిటిసి నమోదు చేయండి (₹/సంవత్సరం):", "basic": "ప్రాథమిక జీతం", "hra": "హెచ్ఆర్ఏ", "pf": "పిఎఫ్", "gratuity": "గ్రాట్యుటీ", "special": "ప్రత్యేక భత్యం"},
    "ta": {"title": "சிடிசி கால்குலேட்டர்", "input": "சிடிசி உள்ளிடவும் (₹/ஆண்டு):", "basic": "அடிப்படை சம்பளம்", "hra": "எச்ஆர்ஏ", "pf": "பிஎப்", "gratuity": "கிராட்டுவிட்டி", "special": "சிறப்பு தொகை"},
    "bn": {"title": "সিটিসি ক্যালকুলেটর", "input": "সিটিসি লিখুন (₹/বছর):", "basic": "মূল বেতন", "hra": "এইচআরএ", "pf": "পিএফ", "gratuity": "গ্র্যাচুইটি", "special": "বিশেষ ভাতা"},
    "mr": {"title": "सीटीसी कॅल्क्युलेटर", "input": "सीटीसी प्रविष्ट करा (₹/वर्ष):", "basic": "मूळ वेतन", "hra": "एचआरए", "pf": "पीएफ", "gratuity": "ग्रॅच्युटी", "special": "विशेष भत्ता"},
    "gu": {"title": "સીટીસી કેલ્ક્યુલેટર", "input": "સીટીસી દાખલ કરો (₹/વર્ષ):", "basic": "મૂળ પગાર", "hra": "એચઆરએ", "pf": "પીએફ", "gratuity": "ગ્રેચ્યુટી", "special": "વિશેષ ભથ્થું"},
    "kn": {"title": "ಸಿಟಿಸಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್", "input": "ಸಿಟಿಸಿ ನಮೂದಿಸಿ (₹/ವರ್ಷ):", "basic": "ಮೂಲ ವೇತನ", "hra": "ಎಚ್ಆರ್ಎ", "pf": "ಪಿಎಫ್", "gratuity": "ಗ್ರಾಚ್ಯುಟಿ", "special": "ವಿಶೇಷ ಭತ್ಯೆ"},
    "ml": {"title": "സിടിസി കാൽക്കുലേറ്റർ", "input": "സിടിസി നൽകുക (₹/വർഷം):", "basic": "അടിസ്ഥാന ശമ്പളം", "hra": "എച്ച്ആർഎ", "pf": "പിഎഫ്", "gratuity": "ഗ്രാറ്റുവിറ്റി", "special": "പ്രത്യേക അലവൻസ്"},
    "pa": {"title": "ਸੀਟੀਸੀ ਕੈਲਕੁਲੇਟਰ", "input": "ਸੀਟੀਸੀ ਦਾਖਲ ਕਰੋ (₹/ਸਾਲ):", "basic": "ਮੂਲ ਤਨਖਾਹ", "hra": "ਐਚਆਰਏ", "pf": "ਪੀਐਫ", "gratuity": "ਗ੍ਰੈਚੁਟੀ", "special": "ਵਿਸ਼ੇਸ਼ ਭੱਤਾ"},
    "or": {"title": "ସିଟିସି କ୍ୟାଲକୁଲେଟର", "input": "ସିଟିସି ପ୍ରବେଶ କରନ୍ତୁ (₹/ବର୍ଷ):", "basic": "ମୂଳ ବେତନ", "hra": "ଏଚଆରଏ", "pf": "ପିଏଫ", "gratuity": "ଗ୍ରାଚ୍ୟୁଟି", "special": "ବିଶେଷ ଭତ୍ତା"},
    "ur": {"title": "سی ٹی سی کیلکولیٹر", "input": "سی ٹی سی درج کریں (₹/سال):", "basic": "بنیادی تنخواہ", "hra": "ایچ آر اے", "pf": "پی ایف", "gratuity": "گریچویٹی", "special": "خصوصی الاؤنس"},
    "as": {"title": "চিটিচি কেলকুলেটৰ", "input": "চিটিচি লিখক (₹/বছৰ):", "basic": "মূল দৰমহা", "hra": "এইচআৰএ", "pf": "পিএফ", "gratuity": "গ্ৰেচুইটি", "special": "বিশেষ ভাতা"}
}

# ---------------- LANGUAGE SELECTION ----------------
selected_lang = st.selectbox(
    "Select Language",
    list(LANGUAGES.keys()),
    index=(
        list(LANGUAGES.values()).index(st.session_state.lang)
        if st.session_state.lang in LANGUAGES.values()
        else 0
    )
)

st.session_state.lang = LANGUAGES[selected_lang]
lang = st.session_state.lang

text = TEXT.get(lang, TEXT["en"])

# ---------------- UI ----------------
st.title(f"📄 {text['title']}")

ctc = st.number_input(text["input"], min_value=0.0, step=10000.0)

if ctc > 0:
    basic = 0.4 * ctc
    hra = 0.2 * ctc
    pf = 0.12 * basic
    gratuity = 0.0481 * basic
    special = ctc - (basic + hra + pf + gratuity)

    st.subheader("🧾 Breakdown")

    st.write(f"{text['basic']}: ₹{basic:,.2f}")
    st.write(f"{text['hra']}: ₹{hra:,.2f}")
    st.write(f"{text['pf']}: ₹{pf:,.2f}")
    st.write(f"{text['gratuity']}: ₹{gratuity:,.2f}")
    st.write(f"{text['special']}: ₹{special:,.2f}")