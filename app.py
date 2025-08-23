import streamlit as st
import base64
import io
import os
from PIL import Image
import speech_recognition as sr
from utils.audio_handler import AudioHandler
from utils.image_analyzer import ImageAnalyzer
from utils.health_assistant import HealthAssistant
from utils.language_handler import LanguageHandler
from data.medical_disclaimers import MEDICAL_DISCLAIMERS
import tempfile
import time

# Page configuration
st.set_page_config(
    page_title="V-AI-DYA - Virtual Health Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_resource
def initialize_components():
    """Initialize and cache expensive components"""
    return {
        'audio_handler': AudioHandler(),
        'image_analyzer': ImageAnalyzer(),
        'health_assistant': HealthAssistant(),
        'language_handler': LanguageHandler()
    }

# Initialize session state with optimized loading
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'current_language' not in st.session_state:
    st.session_state.current_language = 'en'

# Load cached components
components = initialize_components()
for component_name, component in components.items():
    if component_name not in st.session_state:
        st.session_state[component_name] = component

def add_custom_css():
    """Add custom CSS for enhanced styling"""
    st.markdown("""
    <style>
    /* Custom CSS for V-AI-DYA */
    .main > div {
        padding-top: 2rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .main .block-container {
        background: rgba(255, 255, 255, 0.95);
        padding: 2rem 3rem;
        border-radius: 20px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        margin: 1rem;
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 10px 30px rgba(79, 172, 254, 0.3);
    }
    
    .logo {
        font-size: 4rem;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    .title {
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-bottom: 0.5rem;
    }
    
    .tagline {
        font-size: 1rem;
        font-style: italic;
        opacity: 0.8;
    }
    
    /* Language selector styling */
    .language-selector {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 10px;
        color: #333;
        font-weight: bold;
        border: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        color: white;
        box-shadow: 0 4px 15px rgba(255, 154, 158, 0.4);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #ffecd2 0%, #fcb69f 100%);
    }
    
    /* Card styling */
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1rem;
            margin: 0.5rem;
        }
        
        .logo {
            font-size: 3rem;
        }
        
        .title {
            font-size: 2rem;
        }
        
        .subtitle {
            font-size: 1rem;
        }
    }
    
    /* Loading animation */
    .loading {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid rgba(102, 126, 234, 0.3);
        border-radius: 50%;
        border-top-color: #667eea;
        animation: spin 1s ease-in-out infinite;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* Health tips styling */
    .health-tip {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        color: white;
        text-align: center;
        font-weight: 500;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    add_custom_css()
    
    # Creative header with new logo
    st.markdown("""
    <div class="header-container">
        <div class="logo">🩺💙🤖</div>
        <div class="title">V-AI-DYA</div>
        <div class="subtitle">Virtual Artificial Intelligence Doctor for Your Assistance</div>
        <div class="tagline">✨ Healing with Intelligence and Caring with Heart ✨</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Creative language selection with enhanced styling
    st.markdown("""
    <div class="language-selector">
        <h3 style="text-align: center; color: #333; margin-bottom: 1rem;">
            🌐 Select Language / भाषा चुनें / ಭಾಷೆಯನ್ನು ಆರಿಸಿ / மொழியை தேர்ந்தெடுக்கவும்
        </h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Language selection with enhanced UI
    language_options = {
        'en': '🇬🇧 English',
        'hi': '🇮🇳 हिंदी (Hindi)',
        'kn': '🇮🇳 ಕನ್ನಡ (Kannada)',
        'ta': '🇮🇳 தமிழ் (Tamil)'
    }
    
    # Responsive columns
    col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
    
    with col1:
        selected_language = st.selectbox(
            "🗣️ Choose Your Language:",
            options=list(language_options.keys()),
            format_func=lambda x: language_options[x],
            index=list(language_options.keys()).index(st.session_state.current_language),
            key="language_selector"
        )
    
    with col2:
        if st.button("🔄 Apply Language", type="secondary", key="apply_lang"):
            if selected_language != st.session_state.current_language:
                st.session_state.current_language = selected_language
                st.success(f"✅ Language changed to {language_options[selected_language]}")
                st.rerun()
    
    with col3:
        st.info(f"🎯 **Current**: {language_options[st.session_state.current_language].split(' ')[1]}")
    
    with col4:
        # Quick language flags
        lang_flags = {'en': '🇬🇧', 'hi': '🇮🇳', 'kn': '🇮🇳', 'ta': '🇮🇳'}
        st.markdown(f"<div style='text-align: center; font-size: 2rem;'>{lang_flags[st.session_state.current_language]}</div>", unsafe_allow_html=True)
    
    # Auto-change language when selection changes
    if selected_language != st.session_state.current_language:
        st.session_state.current_language = selected_language
        st.rerun()
    
    st.divider()
    
    # Enhanced sidebar with creative styling
    with st.sidebar:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            text-align: center;
        ">
            <h2 style="color: white; margin: 0;">⚙️ Settings Panel</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced quick language switcher with card style
        st.markdown("""
        <div class="info-card">
            <h4 style="text-align: center; color: #667eea;">🌍 Quick Language Switch</h4>
        </div>
        """, unsafe_allow_html=True)
        
        lang_buttons_col1, lang_buttons_col2 = st.columns(2)
        
        with lang_buttons_col1:
            if st.button("🇬🇧 EN", key="quick_en", use_container_width=True):
                st.session_state.current_language = 'en'
                st.balloons()
                st.rerun()
            if st.button("🇮🇳 हिं", key="quick_hi", use_container_width=True):
                st.session_state.current_language = 'hi'
                st.balloons()
                st.rerun()
                
        with lang_buttons_col2:
            if st.button("🇮🇳 ಕನ್", key="quick_kn", use_container_width=True):
                st.session_state.current_language = 'kn'
                st.balloons()
                st.rerun()
            if st.button("🇮🇳 தமி", key="quick_ta", use_container_width=True):
                st.session_state.current_language = 'ta'
                st.balloons()
                st.rerun()
        
        st.divider()
        
        # Enhanced language detection settings
        st.markdown("""
        <div class="info-card">
            <h4 style="text-align: center; color: #667eea;">🔍 Smart Language Detection</h4>
        </div>
        """, unsafe_allow_html=True)
        auto_detect = st.checkbox(
            "Auto-detect input language" if st.session_state.current_language == 'en' 
            else "इनपुट भाषा का स्वतः पता लगाएं" if st.session_state.current_language == 'hi'
            else "ಇನ್‌ಪುಟ್ ಭಾಷೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಮಾಡಿ" if st.session_state.current_language == 'kn'
            else "உள்ளீட்டு மொழியை தானாக கண்டறிக", 
            value=True,
            key="auto_detect_lang"
        )
        
        # Enhanced audio settings
        st.markdown("""
        <div class="info-card">
            <h4 style="text-align: center; color: #667eea;">🔊 Audio Controls</h4>
        </div>
        """, unsafe_allow_html=True)
        audio_speed = st.slider(
            "Speech Speed" if st.session_state.current_language == 'en'
            else "वाणी गति" if st.session_state.current_language == 'hi'
            else "ಮಾತಿನ ವೇಗ" if st.session_state.current_language == 'kn'
            else "பேச்சு வேகம்",
            0.5, 2.0, 1.0, 0.1
        )
        auto_play = st.checkbox(
            "Auto-play responses" if st.session_state.current_language == 'en'
            else "उत्तर स्वतः चलाएं" if st.session_state.current_language == 'hi' 
            else "ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸ್ವಯಂ-ಪ್ಲೇ ಮಾಡಿ" if st.session_state.current_language == 'kn'
            else "பதில்களை தானாக இயக்கு", 
            value=True
        )
        
        st.divider()
        
        # Clear conversation
        clear_button_text = {
            'en': "🗑️ Clear Conversation",
            'hi': "🗑️ बातचीत साफ़ करें",
            'kn': "🗑️ ಸಂಭಾಷಣೆಯನ್ನು ಸಾಫ್ ಮಾಡಿ",
            'ta': "🗑️ உரையாடலை அழிக்கவும்"
        }
        
        if st.button(clear_button_text.get(st.session_state.current_language, clear_button_text['en'])):
            st.session_state.conversation_history = []
            success_messages = {
                'en': "Conversation history cleared!",
                'hi': "बातचीत का इतिहास साफ़ हो गया!",
                'kn': "ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸ ಸಾಫ್ ಮಾಡಲಾಗಿದೆ!",
                'ta': "உரையாடல் வரலாறு அழிக்கப்பட்டது!"
            }
            st.success(success_messages.get(st.session_state.current_language, success_messages['en']))
            st.rerun()
    
    # Enhanced medical disclaimer with creative styling
    current_lang = st.session_state.current_language
    disclaimer_text = MEDICAL_DISCLAIMERS.get(current_lang, MEDICAL_DISCLAIMERS['en'])
    
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        padding: 1rem;
        border-radius: 15px;
        margin: 1rem 0;
        border-left: 5px solid #ff6b6b;
    ">
        <details>
            <summary style="cursor: pointer; font-weight: bold; color: #d63031;">
                ⚠️ Important Medical Disclaimer / चिकित्सा अस्वीकरण / ವೈದ್ಯಕೀಯ ನಿರಾಕರಣೆ
            </summary>
            <div style="margin-top: 1rem; color: #2d3436;">
    """, unsafe_allow_html=True)
    st.warning(disclaimer_text)
    st.markdown("</div></details></div>", unsafe_allow_html=True)
    
    # Main interface tabs
    tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "🎤 Voice Input", "📷 Image Analysis", "📋 History"])
    
    # Enhanced tabs with creative styling and responsive design
    st.markdown("<br>", unsafe_allow_html=True)
    tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "🎤 Voice Input", "📷 Image Analysis", "📋 History"])
    
    with tab1:
        chat_interface()
    
    with tab2:
        voice_interface()
    
    with tab3:
        image_interface()
    
    with tab4:
        history_interface()

def chat_interface():
    # Creative header with enhanced styling
    headers = {
        'en': "💬 Smart Health Chat",
        'hi': "💬 स्मार्ट स्वास्थ्य चैट", 
        'kn': "💬 ಸ್ಮಾರ್ಟ್ ಆರೋಗ್ಯ ಚ್ಯಾಟ್",
        'ta': "💬 ஸ்மார்ட் சுகாதார அரட்டை"
    }
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 1rem;
    ">
        <h2 style="color: white; margin: 0;">{headers.get(st.session_state.current_language, headers['en'])}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced health tips section
    tip_labels = {
        'en': "💡 AI Health Tips & Wellness Advice",
        'hi': "💡 AI स्वास्थ्य सुझाव और कल्याण सलाह",
        'kn': "💡 AI ಆರೋಗ್ಯ ಸಲಹೆಗಳು ಮತ್ತು ಯೋಗಕ್ಷೇಮ ಸಲಹೆ", 
        'ta': "💡 AI சுகாதார குறிப்புகள் மற்றும் நல்வாழ்வு ஆலோசனை"
    }
    
    with st.expander(tip_labels.get(st.session_state.current_language, tip_labels['en'])):
        category_labels = {
            'en': ["General Wellness", "Nutrition", "Exercise", "Mental Health"],
            'hi': ["सामान्य कल्याण", "पोषण", "व्यायाम", "मानसिक स्वास्थ्य"],
            'kn': ["ಸಾಮಾನ್ಯ ಯೋಗಕ್ಷೇಮ", "ಪೋಷಣೆ", "ವ್ಯಾಯಾಮ", "ಮಾನಸಿಕ ಆರೋಗ್ಯ"],
            'ta': ["பொது நலன்", "ஊட்டச்சத்து", "உடற்பயிற்சி", "மன நலம்"]
        }
        
        categories = category_labels.get(st.session_state.current_language, category_labels['en'])
        tip_category = st.selectbox(
            "Choose category:" if st.session_state.current_language == 'en' else "श्रेणी चुनें:" if st.session_state.current_language == 'hi' else "ವರ್ಗವನ್ನು ಆಯ್ಕೆ ಮಾಡಿ:" if st.session_state.current_language == 'kn' else "வகையை தேர்ந்தெடுக்கவும்:", 
            categories,
            key="tip_category"
        )
        
        button_text = {
            'en': "Get Tip",
            'hi': "सुझाव प्राप्त करें",
            'kn': "ಸಲಹೆಯನ್ನು ಪಡೆಯಿರಿ",
            'ta': "குறிப்பைப் பெறுக"
        }
        
        if st.button(button_text.get(st.session_state.current_language, button_text['en']), key="get_tip"):
            tip = st.session_state.health_assistant.get_health_tips("general")
            st.markdown(f"""
            <div class="health-tip">
                🎯 {tip}
            </div>
            """, unsafe_allow_html=True)
            generate_and_play_audio(tip, auto_play=False)
    
    # Chat input with multilingual placeholders
    input_labels = {
        'en': "Describe your symptoms or ask a health question:",
        'hi': "अपने लक्षण बताएं या स्वास्थ्य से संबंधित प्रश्न पूछें:",
        'kn': "ನಿಮ್ಮ ಲಕ್ಷಣಗಳನ್ನು ವಿವರಿಸಿ ಅಥವಾ ಆರೋಗ್ಯ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ:",
        'ta': "உங்கள் அறிகுறிகளை விவரிக்கவும் அல்லது சுகாதார கேள்வி கேட்கவும்:"
    }
    
    placeholders = {
        'en': "Type your message here...",
        'hi': "अपना संदेश यहाँ लिखें...",
        'kn': "ನಿಮ್ಮ ಸಂದೇಶವನ್ನು ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ...",
        'ta': "உங்கள் செய்தியை இங்கே தட்டச்சு செய்யவும்..."
    }
    
    user_input = st.text_area(
        input_labels.get(st.session_state.current_language, input_labels['en']),
        placeholder=placeholders.get(st.session_state.current_language, placeholders['en']),
        height=100,
        key="chat_input"
    )
    
    col1, col2 = st.columns([1, 4])
    
    # Multilingual button text
    send_button_text = {
        'en': "Send Message",
        'hi': "संदेश भेजें",
        'kn': "ಸಂದೇಶ ಕಳುಹಿಸಿ",
        'ta': "செய்தி அனுப்பு"
    }
    
    translate_button_text = {
        'en': "🔄 Auto-Translate & Send",
        'hi': "🔄 अनुवाद करें और भेजें",
        'kn': "🔄 ಅನುವಾದಿಸಿ ಮತ್ತು ಕಳುಹಿಸಿ",
        'ta': "🔄 மொழிபெயர்த்து அனுப்பு"
    }
    
    with col1:
        if st.button(send_button_text.get(st.session_state.current_language, send_button_text['en']), type="primary"):
            if user_input.strip():
                process_text_input(user_input)
                st.rerun()
    
    with col2:
        if st.button(translate_button_text.get(st.session_state.current_language, translate_button_text['en'])):
            if user_input.strip():
                # Detect language and translate if needed
                detected_lang = st.session_state.language_handler.detect_language(user_input)
                if detected_lang != st.session_state.current_language:
                    translated = st.session_state.language_handler.translate_text(
                        user_input, detected_lang, st.session_state.current_language
                    )
                    
                    translation_info = {
                        'en': f"Translated from {detected_lang} to {st.session_state.current_language}",
                        'hi': f"{detected_lang} से {st.session_state.current_language} में अनुवादित",
                        'kn': f"{detected_lang} ನಿಂದ {st.session_state.current_language} ಗೆ ಅನುವಾದಿಸಲಾಗಿದೆ",
                        'ta': f"{detected_lang} இலிருந்து {st.session_state.current_language} க்கு மொழிபெயர்க்கப்பட்டது"
                    }
                    
                    st.info(translation_info.get(st.session_state.current_language, translation_info['en']))
                    process_text_input(translated)
                else:
                    process_text_input(user_input)
                st.rerun()
    
    # Display recent conversation
    display_recent_conversation()

def voice_interface():
    # Enhanced voice interface header
    voice_headers = {
        'en': "🎤 AI Voice Assistant",
        'hi': "🎤 AI आवाज़ सहायक",
        'kn': "🎤 AI ಧ್ವನಿ ಸಹಾಯಕ",
        'ta': "🎤 AI குரல் உதவியாளர்"
    }
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 1rem;
    ">
        <h2 style="color: white; margin: 0;">{voice_headers.get(st.session_state.current_language, voice_headers['en'])}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Voice recording tips
    tips_text = {
        'en': "🎯 **Voice Recording Tips**: Speak clearly, minimize background noise, hold device 6 inches from mouth",
        'hi': "🎯 **आवाज़ रिकॉर्डिंग टिप्स**: स्पष्ट बोलें, बैकग्राउंड शोर कम करें, डिवाइस को मुंह से 6 इंच दूर रखें",
        'kn': "🎯 **ಧ್ವನಿ ರೆಕಾರ್ಡಿಂಗ್ ಸಲಹೆಗಳು**: ಸ್ಪಷ್ಟವಾಗಿ ಮಾತನಾಡಿ, ಹಿನ್ನೆಲೆ ಶಬ್ದವನ್ನು ಕಡಿಮೆ ಮಾಡಿ",
        'ta': "🎯 **குரல் பதிவு உதவிக்குறிப்புகள்**: தெளிவாக பேசுங்கள், பின்னணி சத்தத்தை குறையுங்கள்"
    }
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #667eea;
    ">
        {tips_text.get(st.session_state.current_language, tips_text['en'])}
    </div>
    """, unsafe_allow_html=True)
    
    # Voice settings with enhanced styling
    with st.expander("🔧 Advanced Voice Settings", expanded=False):
        col_a, col_b = st.columns(2)
        with col_a:
            timeout_setting = st.slider("Recording Timeout (seconds)", 3, 15, 5, key="voice_timeout")
        with col_b:
            auto_translate = st.checkbox("Auto-translate detected language", value=True, key="auto_translate")
    
    # Main voice interface with responsive columns
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1.5rem;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 1rem;
        ">
            <h3 style="color: white; margin: 0;">🎙️ Live Voice Recording</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced recording button
        record_button_text = {
            'en': "🎤 Start Recording",
            'hi': "🎤 रिकॉर्डिंग शुरू करें",
            'kn': "🎤 ರೆಕಾರ್ಡಿಂಗ್ ಪ್ರಾರಂಭಿಸಿ",
            'ta': "🎤 பதிவைத் தொடங்கவும்"
        }
        
        if st.button(record_button_text.get(st.session_state.current_language, record_button_text['en']), type="primary", use_container_width=True):
            with st.spinner("🔊 Listening... Please speak clearly"):
                try:
                    audio_text = st.session_state.audio_handler.speech_to_text(
                        language=st.session_state.current_language
                    )
                    if audio_text:
                        st.success(f"✅ Recognized: {audio_text}")
                        st.balloons()
                        process_text_input(audio_text)
                        st.rerun()
                    else:
                        st.error("❌ Could not understand audio. Please try again.")
                except Exception as e:
                    st.error(f"⚠️ Voice recognition error: {str(e)}")
    
    with col2:
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
            padding: 1.5rem;
            border-radius: 15px;
            margin-bottom: 1rem;
        ">
            <h3 style="color: white; text-align: center; margin-top: 0;">💡 Smart Voice Tips</h3>
            <ul style="color: white; margin: 0;">
                <li>🎯 Speak clearly and slowly</li>
                <li>🔇 Minimize background noise</li>
                <li>🌐 Use your selected language</li>
                <li>🎤 Allow microphone access</li>
                <li>📱 Hold device 6 inches away</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Audio file upload option
    st.subheader("📁 Upload Audio File")
    uploaded_audio = st.file_uploader(
        "Choose an audio file",
        type=['wav', 'mp3', 'ogg', 'flac'],
        help="Upload an audio file for speech recognition"
    )
    
    if uploaded_audio is not None:
        if st.button("Process Audio File"):
            with st.spinner("Processing audio file..."):
                try:
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
                        tmp_file.write(uploaded_audio.read())
                        tmp_file_path = tmp_file.name
                    
                    # Process audio file
                    audio_text = st.session_state.audio_handler.process_audio_file(
                        tmp_file_path, st.session_state.current_language
                    )
                    
                    # Clean up temporary file
                    os.unlink(tmp_file_path)
                    
                    if audio_text:
                        st.success(f"Recognized from file: {audio_text}")
                        process_text_input(audio_text)
                        st.rerun()
                    else:
                        st.error("Could not process audio file.")
                except Exception as e:
                    st.error(f"Audio processing error: {str(e)}")

def image_interface():
    # Enhanced image interface header
    image_headers = {
        'en': "📷 AI Medical Image Analysis",
        'hi': "📷 AI चिकित्सा छवि विश्लेषण",
        'kn': "📷 AI ವೈದ್ಯಕೀಯ ಚಿತ್ರ ವಿಶ್ಲೇಷಣೆ",
        'ta': "📷 AI மருத்துவ படம் பகுப்பாய்வு"
    }
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 1rem;
    ">
        <h2 style="color: #d63031; margin: 0;">{image_headers.get(st.session_state.current_language, image_headers['en'])}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced image analysis tips
    tips_text = {
        'en': "🔍 **Professional Image Tips**: Good lighting, clear focus, minimal background, appropriate distance",
        'hi': "🔍 **प्रोफेशनल इमेज टिप्स**: अच्छी रोशनी, स्पष्ट फोकस, न्यूनतम बैकग्राउंड, उचित दूरी",
        'kn': "🔍 **ವೃತ್ತಿಪರ ಚಿತ್ರ ಸಲಹೆಗಳು**: ಉತ್ತಮ ಬೆಳಕು, ಸ್ಪಷ್ಟ ಫೋಕಸ್, ಕಡಿಮೆ ಹಿನ್ನೆಲೆ",
        'ta': "🔍 **தொழில்முறை படம் குறிப்புகள்**: நல்ல வெளிச்சம், தெளிவான கவனம், குறைந்த பின்னணி"
    }
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #00b894;
    ">
        {tips_text.get(st.session_state.current_language, tips_text['en'])}
    </div>
    """, unsafe_allow_html=True)
    
    # File upload with enhanced styling
    upload_labels = {
        'en': "📤 Upload Medical Image for AI Analysis",
        'hi': "📤 AI विश्लेषण के लिए मेडिकल इमेज अपलोड करें",
        'kn': "📤 AI ವಿಶ್ಲೇಷಣೆಗಾಗಿ ವೈದ್ಯಕೀಯ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        'ta': "📤 AI பகுப்பாய்வுக்கான மருத்துவ படத்தை பதிவேற்றவும்"
    }
    
    uploaded_image = st.file_uploader(
        upload_labels.get(st.session_state.current_language, upload_labels['en']),
        type=['png', 'jpg', 'jpeg'],
        help="Upload clear images of symptoms, wounds, or skin conditions for AI preliminary analysis",
        key="image_upload"
    )
    
    if uploaded_image is not None:
        # Display uploaded image
        image = Image.open(uploaded_image)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.image(image, caption="Uploaded Image", use_column_width=True)
        
        with col2:
            st.subheader("Image Analysis Options")
            
            analysis_type = st.selectbox(
                "Select analysis type:",
                ["General Symptom Analysis", "Skin Condition Check", "Wound Assessment", "Rash Evaluation"]
            )
            
            if st.button("🔍 Analyze Image", type="primary"):
                with st.spinner("Analyzing image..."):
                    try:
                        analysis_result = st.session_state.image_analyzer.analyze_medical_image(
                            image, analysis_type
                        )
                        
                        st.subheader("📊 Analysis Results")
                        st.write(analysis_result['description'])
                        
                        if analysis_result['recommendations']:
                            st.subheader("💡 Recommendations")
                            for rec in analysis_result['recommendations']:
                                st.write(f"• {rec}")
                        
                        # Generate audio response for the analysis
                        if st.session_state.current_language != 'en':
                            translated_result = st.session_state.language_handler.translate_text(
                                analysis_result['description'], 'en', st.session_state.current_language
                            )
                            audio_content = translated_result
                        else:
                            audio_content = analysis_result['description']
                        
                        # Add to conversation history
                        conversation_entry = {
                            'type': 'image_analysis',
                            'timestamp': time.time(),
                            'image_analysis': analysis_result,
                            'language': st.session_state.current_language,
                            'audio_content': audio_content
                        }
                        st.session_state.conversation_history.append(conversation_entry)
                        
                        # Generate and play audio with progress
                        generate_and_play_audio(audio_content, auto_play=False)
                        
                    except Exception as e:
                        st.error(f"Image analysis error: {str(e)}")

def history_interface():
    # Enhanced history interface header
    history_headers = {
        'en': "📋 Smart Conversation History",
        'hi': "📋 स्मार्ट बातचीत का इतिहास",
        'kn': "📋 ಸ್ಮಾರ್ಟ್ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸ",
        'ta': "📋 ஸ்மார்ட் உரையாடல் வரலாறு"
    }
    
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 1rem;
    ">
        <h2 style="color: #2d3436; margin: 0;">{history_headers.get(st.session_state.current_language, history_headers['en'])}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.conversation_history:
        empty_messages = {
            'en': "💬 No conversation history yet. Start chatting to see your interactive health journey here!",
            'hi': "💬 अभी तक कोई बातचीत का इतिहास नहीं है। यहाँ अपनी इंटरैक्टिव स्वास्थ्य यात्रा देखने के लिए चैट करना शुरू करें!",
            'kn': "💬 ಇನ್ನೂ ಯಾವುದೇ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವಿಲ್ಲ। ನಿಮ್ಮ ಇಂಟರ್ಯಾಕ್ಟಿವ್ ಆರೋಗ್ಯ ಪ್ರಯಾಣವನ್ನು ಇಲ್ಲಿ ನೋಡಲು ಚಾಟ್ ಮಾಡಲು ಪ್ರಾರಂಭಿಸಿ!",
            'ta': "💬 இன்னும் உரையாடல் வரலாறு இல்லை. உங்கள் ஊடாடும் சுகாதார பயணத்தை இங்கே பார்க்க அரட்டையைத் தொடங்குங்கள்!"
        }
        
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            margin: 1rem 0;
        ">
            <h3 style="color: white; margin: 0;">{empty_messages.get(st.session_state.current_language, empty_messages['en'])}</h3>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Enhanced filter options with better styling
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    ">
        <h4 style="text-align: center; color: #d63031; margin: 0;">🔍 Filter Your Health Journey</h4>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3, gap="medium")
    
    filter_labels = {
        'en': ["📝 Show Text Messages", "🎤 Show Voice Messages", "📷 Show Image Analysis"],
        'hi': ["📝 टेक्स्ट संदेश दिखाएं", "🎤 आवाज़ संदेश दिखाएं", "📷 छवि विश्लेषण दिखाएं"],
        'kn': ["📝 ಪಠ್ಯ ಸಂದೇಶಗಳನ್ನು ತೋರಿಸಿ", "🎤 ಧ್ವನಿ ಸಂದೇಶಗಳನ್ನು ತೋರಿಸಿ", "📷 ಚಿತ್ರ ವಿಶ್ಲೇಷಣೆಯನ್ನು ತೋರಿಸಿ"],
        'ta': ["📝 உரை செய்திகளைக் காட்டு", "🎤 குரல் செய்திகளைக் காட்டு", "📷 படம் பகுப்பாய்வைக் காட்டு"]
    }
    
    labels = filter_labels.get(st.session_state.current_language, filter_labels['en'])
    
    with col1:
        show_text = st.checkbox(labels[0], value=True)
    with col2:
        show_voice = st.checkbox(labels[1], value=True)
    with col3:
        show_images = st.checkbox(labels[2], value=True)
    
    # Display conversation history
    for i, entry in enumerate(reversed(st.session_state.conversation_history)):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(entry['timestamp']))
        
        if entry['type'] == 'text' and show_text:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 1rem;
                border-radius: 10px;
                margin: 0.5rem 0;
                color: white;
            ">
                <strong>💬 Text Chat - {timestamp}</strong>
            </div>
            """, unsafe_allow_html=True)
            
            with st.container():
                st.markdown(f"**👤 You:** {entry['user_input']}")
                st.markdown(f"**🤖 V-AI-DYA:** {entry['response']}")
                
                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button(f"🔊 Play Audio {i}", key=f"play_text_{i}"):
                        generate_and_play_audio(entry['response'])
        
        elif entry['type'] == 'voice' and show_voice:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
                padding: 1rem;
                border-radius: 10px;
                margin: 0.5rem 0;
                color: white;
            ">
                <strong>🎤 Voice Chat - {timestamp}</strong>
            </div>
            """, unsafe_allow_html=True)
            
            with st.container():
                st.markdown(f"**🗣️ Recognized Speech:** {entry['user_input']}")
                st.markdown(f"**🤖 V-AI-DYA:** {entry['response']}")
                
                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button(f"🔊 Play Audio {i}", key=f"play_voice_{i}"):
                        generate_and_play_audio(entry['response'])
        
        elif entry['type'] == 'image_analysis' and show_images:
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
                padding: 1rem;
                border-radius: 10px;
                margin: 0.5rem 0;
                color: #d63031;
            ">
                <strong>📷 Image Analysis - {timestamp}</strong>
            </div>
            """, unsafe_allow_html=True)
            
            with st.container():
                st.markdown(f"**🔍 AI Analysis:** {entry['image_analysis']['description']}")
                if entry['image_analysis']['recommendations']:
                    st.markdown("**💡 Recommendations:**")
                    for rec in entry['image_analysis']['recommendations']:
                        st.markdown(f"• {rec}")
                
                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button(f"🔊 Play Audio {i}", key=f"play_image_{i}"):
                        generate_and_play_audio(entry['audio_content'])

def process_text_input(user_input):
    """Optimized text input processing with caching"""
    try:
        # Show processing indicator
        with st.spinner("Processing your request..."):
            # Get health assistant response
            response = st.session_state.health_assistant.get_response(
                user_input, st.session_state.current_language
            )
            
            # Add to conversation history (limit history size for performance)
            conversation_entry = {
                'type': 'text',
                'timestamp': time.time(),
                'user_input': user_input,
                'response': response,
                'language': st.session_state.current_language
            }
            
            # Maintain conversation history limit
            if len(st.session_state.conversation_history) > 50:
                st.session_state.conversation_history = st.session_state.conversation_history[-30:]
            
            st.session_state.conversation_history.append(conversation_entry)
            
            # Generate and play audio
            generate_and_play_audio(response)
        
    except Exception as e:
        st.error(f"Error processing input: {str(e)}")

def generate_and_play_audio(text, auto_play=True):
    """Optimized audio generation with better error handling"""
    try:
        if len(text) > 500:  # Truncate very long text for audio
            text = text[:497] + "..."
            
        with st.spinner("Generating audio..."):
            audio_data = st.session_state.audio_handler.text_to_speech(
                text, st.session_state.current_language
            )
            
        if audio_data:
            # Use optimized audio player
            audio_html = st.session_state.audio_handler.create_audio_player_html(
                audio_data, autoplay=auto_play, controls=True
            )
            st.markdown(audio_html, unsafe_allow_html=True)
        else:
            st.info("Audio generation temporarily unavailable. Response shown as text.")
            
    except Exception as e:
        st.info("Audio generation temporarily unavailable. Response shown as text.")

def display_recent_conversation():
    """Display the most recent conversation entries"""
    if st.session_state.conversation_history:
        st.subheader("Recent Conversation")
        
        # Show last 3 entries
        recent_entries = st.session_state.conversation_history[-3:]
        
        for entry in recent_entries:
            timestamp = time.strftime("%H:%M:%S", time.localtime(entry['timestamp']))
            
            if entry['type'] in ['text', 'voice']:
                with st.chat_message("user"):
                    st.write(entry['user_input'])
                
                with st.chat_message("assistant"):
                    st.write(entry['response'])
                    
                    # Add replay audio button
                    if st.button(f"🔊 Replay ({timestamp})", key=f"replay_{entry['timestamp']}"):
                        generate_and_play_audio(entry['response'])
            
            elif entry['type'] == 'image_analysis':
                with st.chat_message("assistant"):
                    st.write("📷 **Image Analysis:**")
                    st.write(entry['image_analysis']['description'])
                    
                    if st.button(f"🔊 Replay Analysis ({timestamp})", key=f"replay_img_{entry['timestamp']}"):
                        generate_and_play_audio(entry['audio_content'])

if __name__ == "__main__":
    main()
