import streamlit as st
import plotly.graph_objects as go

# Multilingual translations
LANG = {
    "en": {"title": "💳 CIBIL Score Estimator", "on_time": "On-time Payments (%)", "credit_util": "Credit Utilization (%)", 
           "credit_age": "Credit History (Years)", "mixed_credit": "Mixed Credit Types", "hard_inquiries": "Hard Inquiries (Last 2 Years)",
           "estimate": "Estimate Score", "score": "Estimated CIBIL Score", "excellent": "Excellent", "good": "Good", 
           "fair": "Fair", "poor": "Poor", "factors": "Score Factors", "tips": "Improvement Tips",
           "tip1": "• Pay all bills on time", "tip2": "• Keep credit utilization below 30%", "tip3": "• Maintain old credit accounts",
           "tip4": "• Avoid frequent credit applications", "language": "Language"},
    "hi": {"title": "💳 सिबिल स्कोर एस्टिमेटर", "on_time": "समय पर भुगतान (%)", "credit_util": "क्रेडिट उपयोग (%)",
           "credit_age": "क्रेडिट इतिहास (वर्ष)", "mixed_credit": "मिश्रित क्रेडिट प्रकार", "hard_inquiries": "हार्ड पूछताछ (पिछले 2 वर्ष)",
           "estimate": "स्कोर अनुमान", "score": "अनुमानित सिबिल स्कोर", "excellent": "उत्कृष्ट", "good": "अच्छा",
           "fair": "ठीक", "poor": "खराब", "factors": "स्कोर कारक", "tips": "सुधार सुझाव",
           "tip1": "• सभी बिलों का समय पर भुगतान करें", "tip2": "• क्रेडिट उपयोग 30% से कम रखें", "tip3": "• पुराने क्रेडिट खाते बनाए रखें",
           "tip4": "• बार-बार क्रेडिट आवेदन से बचें", "language": "भाषा"},
    "ta": {"title": "💳 சிபில் ஸ்கோர் மதிப்பீட்டாளர்", "on_time": "சரியான நேரத்தில் பணம் செலுத்துதல் (%)", "credit_util": "கடன் பயன்பாடு (%)",
           "credit_age": "கடன் வரலாறு (ஆண்டுகள்)", "mixed_credit": "கலப்பு கடன் வகைகள்", "hard_inquiries": "கடினமான விசாரணைகள் (கடந்த 2 ஆண்டுகள்)",
           "estimate": "மதிப்பீடு செய்", "score": "மதிப்பிடப்பட்ட சிபில் ஸ்கோர்", "excellent": "சிறந்த", "good": "நல்ல",
           "fair": "சராசரி", "poor": "மோசமான", "factors": "ஸ்கோர் காரணிகள்", "tips": "மேம்பாட்டு குறிப்புகள்",
           "tip1": "• அனைத்து கட்டணங்களையும் சரியான நேரத்தில் செலுத்துங்கள்", "tip2": "• கடன் பயன்பாட்டை 30% க்கும் கீழ் வைத்திருங்கள்", 
           "tip3": "• பழைய கடன் கணக்குகளை பராமரிக்கவும்", "tip4": "• அடிக்கடி கடன் விண்ணப்பங்களை தவிர்க்கவும்", "language": "மொழி"},
    "te": {"title": "💳 సిబిల్ స్కోర్ అంచనా", "on_time": "సమయానికి చెల్లింపులు (%)", "credit_util": "క్రెడిట్ వినియోగం (%)",
           "credit_age": "క్రెడిట్ చరిత్ర (సంవత్సరాలు)", "mixed_credit": "మిశ్రమ క్రెడిట్ రకాలు", "hard_inquiries": "కఠిన విచారణలు (గత 2 సంవత్సరాలు)",
           "estimate": "స్కోర్ అంచనా", "score": "అంచనా వేయబడిన సిబిల్ స్కోర్", "excellent": "అద్భుతమైన", "good": "మంచి",
           "fair": "సాధారణ", "poor": "చెడు", "factors": "స్కోర్ కారకాలు", "tips": "మెరుగుదల చిట్కాలు",
           "tip1": "• అన్ని బిల్లులను సమయానికి చెల్లించండి", "tip2": "• క్రెడిట్ వినియోగాన్ని 30% కంటే తక్కువగా ఉంచండి",
           "tip3": "• పాత క్రెడిట్ ఖాతాలను నిర్వహించండి", "tip4": "• తరచుగా క్రెడిట్ అప్లికేషన్లను నివారించండి", "language": "భాష"},
    "bn": {"title": "💳 সিবিল স্কোর এস্টিমেটর", "on_time": "সময়মতো পেমেন্ট (%)", "credit_util": "ক্রেডিট ব্যবহার (%)",
           "credit_age": "ক্রেডিট ইতিহাস (বছর)", "mixed_credit": "মিশ্র ক্রেডিট ধরন", "hard_inquiries": "কঠোর অনুসন্ধান (গত ২ বছর)",
           "estimate": "স্কোর অনুমান", "score": "অনুমানিত সিবিল স্কোর", "excellent": "চমৎকার", "good": "ভাল",
           "fair": "সাধারণ", "poor": "খারাপ", "factors": "স্কোর কারণ", "tips": "উন্নতির টিপস",
           "tip1": "• সব বিল সময়মত পরিশোধ করুন", "tip2": "• ক্রেডিট ব্যবহার ৩০% এর নিচে রাখুন",
           "tip3": "• পুরানো ক্রেডিট অ্যাকাউন্ট বজায় রাখুন", "tip4": "• ঘন ঘন ক্রেডিট আবেদন এড়িয়ে চলুন", "language": "ভাষা"},
    "gu": {"title": "💳 સિબિલ સ્કોર અંદાજકર્તા", "on_time": "સમયસર ચૂકવણી (%)", "credit_util": "ક્રેડિટ ઉપયોગ (%)",
           "credit_age": "ક્રેડિટ ઇતિહાસ (વર્ષો)", "mixed_credit": "મિશ્ર ક્રેડિટ પ્રકારો", "hard_inquiries": "કઠોર પૂછપરછ (છેલ્લા 2 વર્ષ)",
           "estimate": "સ્કોર અંદાજ", "score": "અનુમાનિત સિબિલ સ્કોર", "excellent": "ઉત્તમ", "good": "સારું",
           "fair": "સામાન્ય", "poor": "ખરાબ", "factors": "સ્કોર પરિબળો", "tips": "સુધારાની ટિપ્સ",
           "tip1": "• બધા બિલ સમયસર ચૂકવો", "tip2": "• ક્રેડિટ ઉપયોગ 30% થી નીચે રાખો",
           "tip3": "• જૂના ક્રેડિટ ખાતા જાળવો", "tip4": "• વારંવાર ક્રેડિટ અરજીઓ ટાળો", "language": "ભાષા"}
}

def get_text(key, lang="en"):
    return LANG.get(lang, LANG["en"]).get(key, key)

def estimate_cibil_score(on_time, credit_util, credit_age, mixed_credit, hard_inquiries):
    score = 300 + on_time * 3 - credit_util * 0.5 + credit_age * 10 + (50 if mixed_credit else 0) - hard_inquiries * 10
    return min(max(score, 300), 900)

def get_score_category(score):
    if score >= 750: return "excellent", "#00C851"
    elif score >= 650: return "good", "#ffbb33"
    elif score >= 550: return "fair", "#ff8800"
    else: return "poor", "#ff4444"

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = 'en'

# Language selector
lang_options = {"English": "en", "हिंदी": "hi", "தமிழ்": "ta", "తెలుగు": "te", "বাংলা": "bn", "ગુજરાતી": "gu"}
selected_lang = st.sidebar.selectbox(
    get_text("language", st.session_state.language),
    options=list(lang_options.keys()),
    index=list(lang_options.values()).index(st.session_state.language)
)
st.session_state.language = lang_options[selected_lang]
lang = st.session_state.language

# Main app
st.title(get_text("title", lang))

col1, col2 = st.columns([2, 1])

with col1:
    on_time = st.slider(get_text("on_time", lang), 0, 100, 85)
    credit_util = st.slider(get_text("credit_util", lang), 0, 100, 30)
    credit_age = st.slider(get_text("credit_age", lang), 0, 30, 5)
    mixed_credit = st.checkbox(get_text("mixed_credit", lang), value=True)
    hard_inquiries = st.slider(get_text("hard_inquiries", lang), 0, 20, 2)

with col2:
    if st.button(get_text("estimate", lang), type="primary"):
        score = estimate_cibil_score(on_time, credit_util, credit_age, mixed_credit, hard_inquiries)
        category, color = get_score_category(score)
        
        # Score display
        st.markdown(f"<h2 style='color: {color}'>{get_text('score', lang)}: {score:.0f}</h2>", unsafe_allow_html=True)
        st.markdown(f"<h4 style='color: {color}'>{get_text(category, lang)}</h4>", unsafe_allow_html=True)
        
        # Score gauge
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': get_text("score", lang)},
            gauge={'axis': {'range': [None, 900]},
                   'bar': {'color': color},
                   'steps': [{'range': [300, 550], 'color': "lightgray"},
                            {'range': [550, 650], 'color': "gray"},
                            {'range': [650, 750], 'color': "lightblue"},
                            {'range': [750, 900], 'color': "lightgreen"}],
                   'threshold': {'line': {'color': "red", 'width': 4},
                                'thickness': 0.75, 'value': 750}}))
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)

# Tips section
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    st.subheader(get_text("factors", lang))
    st.write(f"• {get_text('on_time', lang)}: {on_time}%")
    st.write(f"• {get_text('credit_util', lang)}: {credit_util}%")
    st.write(f"• {get_text('credit_age', lang)}: {credit_age} years")
    st.write(f"• {get_text('mixed_credit', lang)}: {'✓' if mixed_credit else '✗'}")
    st.write(f"• {get_text('hard_inquiries', lang)}: {hard_inquiries}")

with col2:
    st.subheader(get_text("tips", lang))
    st.write(get_text("tip1", lang))
    st.write(get_text("tip2", lang))
    st.write(get_text("tip3", lang))
    st.write(get_text("tip4", lang))