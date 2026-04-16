import streamlit as st
import pandas as pd
import json
from datetime import datetime
import io

# Multilingual language configuration
LANG_CONFIG = {
    'en': {'name': 'English', 'export': 'Export Data', 'format': 'Format', 'download': 'Download', 'success': 'Export successful!', 'no_data': 'No data available', 'preview': 'Data Preview'},
    'hi': {'name': 'हिंदी', 'export': 'डेटा निर्यात', 'format': 'प्रारूप', 'download': 'डाउनलोड', 'success': 'निर्यात सफल!', 'no_data': 'डेटा उपलब्ध नहीं', 'preview': 'डेटा पूर्वावलोकन'},
    'bn': {'name': 'বাংলা', 'export': 'ডেটা রপ্তানি', 'format': 'ফরম্যাট', 'download': 'ডাউনলোড', 'success': 'রপ্তানি সফল!', 'no_data': 'ডেটা নেই', 'preview': 'ডেটা পূর্বরূপ'},
    'te': {'name': 'తెలుగు', 'export': 'డేటా ఎక్స్‌పోర్ట్', 'format': 'ఫార్మాట్', 'download': 'డౌన్‌లోడ్', 'success': 'ఎక్స్‌పోర్ట్ విజయవంతం!', 'no_data': 'డేటా లేదు', 'preview': 'డేటా ప్రివ్యూ'},
    'ta': {'name': 'தமிழ்', 'export': 'தரவு ஏற்றுமதி', 'format': 'வடிவம்', 'download': 'பதிவிறக்கம்', 'success': 'ஏற்றுமதி வெற்றி!', 'no_data': 'தரவு இல்லை', 'preview': 'தரவு முன்னோட்டம்'},
    'mr': {'name': 'मराठी', 'export': 'डेटा निर्यात', 'format': 'स्वरूप', 'download': 'डाउनलोड', 'success': 'निर्यात यशस्वी!', 'no_data': 'डेटा नाही', 'preview': 'डेटा पूर्वावलोकन'},
    'gu': {'name': 'ગુજરાતી', 'export': 'ડેટા નિકાસ', 'format': 'ફોર્મેટ', 'download': 'ડાઉનલોડ', 'success': 'નિકાસ સફળ!', 'no_data': 'ડેટા નથી', 'preview': 'ડેટા પ્રીવ્યુ'},
    'kn': {'name': 'ಕನ್ನಡ', 'export': 'ಡೇಟಾ ರಫ್ತು', 'format': 'ಫಾರ್ಮ್ಯಾಟ್', 'download': 'ಡೌನ್‌ಲೋಡ್', 'success': 'ರಫ್ತು ಯಶಸ್ವಿ!', 'no_data': 'ಡೇಟಾ ಇಲ್ಲ', 'preview': 'ಡೇಟಾ ಪ್ರಿವ್ಯೂ'},
    'ml': {'name': 'മലയാളം', 'export': 'ഡാറ്റ എക്സ്പോർട്ട്', 'format': 'ഫോർമാറ്റ്', 'download': 'ഡൗൺലോഡ്', 'success': 'എക്സ്പോർട്ട് വിജയം!', 'no_data': 'ഡാറ്റ ഇല്ല', 'preview': 'ഡാറ്റ പ്രിവ്യൂ'},
    'pa': {'name': 'ਪੰਜਾਬੀ', 'export': 'ਡੇਟਾ ਨਿਰਯਾਤ', 'format': 'ਫਾਰਮੈਟ', 'download': 'ਡਾਊਨਲੋਡ', 'success': 'ਨਿਰਯਾਤ ਸਫਲ!', 'no_data': 'ਡੇਟਾ ਨਹੀਂ', 'preview': 'ਡੇਟਾ ਪ੍ਰੀਵਿਊ'},
    'ur': {'name': 'اردو', 'export': 'ڈیٹا ایکسپورٹ', 'format': 'فارمیٹ', 'download': 'ڈاؤن لوڈ', 'success': 'ایکسپورٹ کامیاب!', 'no_data': 'ڈیٹا نہیں', 'preview': 'ڈیٹا پیش منظر'}
}

def get_text(key, lang='en'):
    """Fetch localized text for given key and language code."""
    return LANG_CONFIG.get(lang, LANG_CONFIG['en']).get(key, key)

def prepare_data(data):
    """Convert any given data structure into a DataFrame."""
    if isinstance(data, dict):
        return pd.DataFrame([data])
    elif isinstance(data, list) and data:
        return pd.DataFrame(data) if all(isinstance(item, dict) for item in data) else pd.DataFrame({'data': data})
    else:
        return pd.DataFrame([{'data': str(data)}])

def export_to_format(df, format_type, filename):
    """Export DataFrame into selected file format with timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    if format_type == 'CSV':
        return df.to_csv(index=False).encode('utf-8'), f"{filename}_{timestamp}.csv", "text/csv"
    
    elif format_type == 'JSON':
        return df.to_json(orient='records', indent=2).encode('utf-8'), f"{filename}_{timestamp}.json", "application/json"
    
    elif format_type == 'TXT':
        content = df.to_string(index=False)
        return content.encode('utf-8'), f"{filename}_{timestamp}.txt", "text/plain"
    
    elif format_type == 'Excel':
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Data')
        return output.getvalue(), f"{filename}_{timestamp}.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

def main():
    """Streamlit app to export user data in multiple formats and languages."""
    
    # Ensure session has default language and sample data
    if 'lang' not in st.session_state:
        st.session_state.lang = 'en'
    if 'sample_data' not in st.session_state:
        st.session_state.sample_data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'age': 30,
            'city': 'Mumbai',
            'timestamp': datetime.now().isoformat()
        }
    
    # Language Selector UI
    col1, col2 = st.columns([3, 1])
    with col2:
        lang_names = {code: config['name'] for code, config in LANG_CONFIG.items()}

        # Convert name back to code if needed
        if st.session_state.lang.lower() in [name.lower() for name in lang_names.values()]:
            reverse_map = {v.lower(): k for k, v in lang_names.items()}
            st.session_state.lang = reverse_map.get(st.session_state.lang.lower(), 'en')

        # Set default if invalid
        if st.session_state.lang not in lang_names:
            st.session_state.lang = 'en'

        selected_lang = st.selectbox(
            "🌐 Language",
            options=list(lang_names.keys()),
            format_func=lambda x: lang_names[x],
            index=list(lang_names.keys()).index(st.session_state.lang)
        )
        st.session_state.lang = selected_lang

    with col1:
        st.title(f"📤 {get_text('export', selected_lang)}")
    
    # Get current data
    data = st.session_state.get('sample_data')
    if not data:
        st.warning(get_text('no_data', selected_lang))
        return
    
    # File format selection and export
    col1, col2 = st.columns([2, 1])
    with col1:
        format_type = st.selectbox(get_text('format', selected_lang), options=['CSV', 'JSON', 'Excel', 'TXT'])

    with col2:
        st.write("")  # spacing
        st.write("")
        export_btn = st.button(f"📥 {get_text('download', selected_lang)}", use_container_width=True)
    
    if export_btn:
        try:
            df = prepare_data(data)
            file_data, filename, mime_type = export_to_format(df, format_type, 'user_data')

            st.download_button(
                label=f"📥 {get_text('download', selected_lang)} {format_type}",
                data=file_data,
                file_name=filename,
                mime=mime_type,
                use_container_width=True
            )
            st.success(get_text('success', selected_lang))
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    # Data Preview Section
    with st.expander(f"📊 {get_text('preview', selected_lang)}"):
        if isinstance(data, dict):
            st.json(data)
        else:
            st.dataframe(prepare_data(data), use_container_width=True)
    
    # Editable sample data
    st.subheader("✏️ Edit Sample Data")
    with st.form("data_form"):
        name = st.text_input("Name", value=data.get('name', ''))
        email = st.text_input("Email", value=data.get('email', ''))
        age = st.number_input("Age", value=data.get('age', 25), min_value=1, max_value=120)
        city = st.text_input("City", value=data.get('city', ''))
        
        if st.form_submit_button("💾 Update Data"):
            st.session_state.sample_data = {
                'name': name,
                'email': email,
                'age': age,
                'city': city,
                'timestamp': datetime.now().isoformat()
            }
            st.success("✅ Data updated!")
            st.rerun()

if __name__ == "__main__":
    main()
