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
    page_icon="🏥",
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

def main():
    st.title("🏥 V-AI-DYA")
    st.subheader("Virtual Artificial Intelligence Doctor for Your Assistance")
    st.caption("*Healing with Intelligence and Caring with Heart*")
    
    # Sidebar for language selection and settings
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Language selection
        language_options = {
            'en': 'English',
            'hi': 'हिंदी (Hindi)',
            'kn': 'ಕನ್ನಡ (Kannada)',
            'ta': 'தமிழ் (Tamil)'
        }
        
        selected_language = st.selectbox(
            "Choose Language / भाषा चुनें / ಭಾಷೆಯನ್ನು ಆರಿಸಿ",
            options=list(language_options.keys()),
            format_func=lambda x: language_options[x],
            index=list(language_options.keys()).index(st.session_state.current_language)
        )
        
        if selected_language != st.session_state.current_language:
            st.session_state.current_language = selected_language
            st.rerun()
        
        # Audio settings
        st.subheader("🔊 Audio Settings")
        audio_speed = st.slider("Speech Speed", 0.5, 2.0, 1.0, 0.1)
        auto_play = st.checkbox("Auto-play responses", value=True)
        
        # Clear conversation
        if st.button("🗑️ Clear Conversation"):
            st.session_state.conversation_history = []
            st.rerun()
    
    # Medical disclaimer
    current_lang = st.session_state.current_language
    disclaimer_text = MEDICAL_DISCLAIMERS.get(current_lang, MEDICAL_DISCLAIMERS['en'])
    
    with st.expander("⚠️ Important Medical Disclaimer / चिकित्सा अस्वीकरण / ವೈದ್ಯಕೀಯ ನಿರಾಕರಣೆ"):
        st.warning(disclaimer_text)
    
    # Main interface tabs
    tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "🎤 Voice Input", "📷 Image Analysis", "📋 History"])
    
    # Use st.container for better performance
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
    st.header("💬 Text Chat")
    
    # Quick health tips
    with st.expander("💡 Quick Health Tips"):
        tip_category = st.selectbox(
            "Choose category:", 
            ["General Wellness", "Nutrition", "Exercise", "Mental Health"],
            key="tip_category"
        )
        
        if st.button("Get Tip", key="get_tip"):
            tip = st.session_state.health_assistant.get_health_tips(tip_category.lower().replace(" ", "_"))
            st.info(tip)
    
    # Chat input with better UX
    user_input = st.text_area(
        "Describe your symptoms or ask a health question:",
        placeholder="Type your message here... आपका संदेश यहाँ लिखें... ನಿಮ್ಮ ಸಂದೇಶವನ್ನು ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ...",
        height=100,
        key="chat_input"
    )
    
    col1, col2 = st.columns([1, 4])
    
    with col1:
        if st.button("Send Message", type="primary"):
            if user_input.strip():
                process_text_input(user_input)
                st.rerun()
    
    with col2:
        if st.button("🔄 Translate & Send"):
            if user_input.strip():
                # Detect language and translate if needed
                detected_lang = st.session_state.language_handler.detect_language(user_input)
                if detected_lang != st.session_state.current_language:
                    translated = st.session_state.language_handler.translate_text(
                        user_input, detected_lang, st.session_state.current_language
                    )
                    st.info(f"Translated from {detected_lang} to {st.session_state.current_language}")
                    process_text_input(translated)
                else:
                    process_text_input(user_input)
                st.rerun()
    
    # Display recent conversation
    display_recent_conversation()

def voice_interface():
    st.header("🎤 Voice Input")
    
    # Voice settings
    with st.expander("🔧 Voice Settings"):
        col_a, col_b = st.columns(2)
        with col_a:
            timeout_setting = st.slider("Recording Timeout (seconds)", 3, 15, 5, key="voice_timeout")
        with col_b:
            auto_translate = st.checkbox("Auto-translate detected language", value=True, key="auto_translate")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎤 Start Voice Recording", type="primary"):
            with st.spinner("Listening... Please speak clearly"):
                try:
                    audio_text = st.session_state.audio_handler.speech_to_text(
                        language=st.session_state.current_language
                    )
                    if audio_text:
                        st.success(f"Recognized: {audio_text}")
                        process_text_input(audio_text)
                        st.rerun()
                    else:
                        st.error("Could not understand audio. Please try again.")
                except Exception as e:
                    st.error(f"Voice recognition error: {str(e)}")
    
    with col2:
        st.info("""
        **Voice Input Tips:**
        - Speak clearly and slowly
        - Minimize background noise
        - Use your selected language
        - Allow microphone access when prompted
        """)
    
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
    st.header("📷 Image Analysis")
    
    # Image analysis tips
    st.info(
        "🔍 **Image Quality Tips:** Ensure good lighting, clear focus, and minimal background. "
        "Take photos from appropriate distance for best analysis results."
    )
    
    uploaded_image = st.file_uploader(
        "Upload an image for analysis",
        type=['png', 'jpg', 'jpeg'],
        help="Upload an image of symptoms, wounds, or skin conditions for preliminary analysis",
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
    st.header("📋 Conversation History")
    
    if not st.session_state.conversation_history:
        st.info("No conversation history yet. Start chatting to see your history here.")
        return
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        show_text = st.checkbox("Show Text Messages", value=True)
    with col2:
        show_voice = st.checkbox("Show Voice Messages", value=True)
    with col3:
        show_images = st.checkbox("Show Image Analysis", value=True)
    
    # Display conversation history
    for i, entry in enumerate(reversed(st.session_state.conversation_history)):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(entry['timestamp']))
        
        if entry['type'] == 'text' and show_text:
            with st.expander(f"💬 Text Message - {timestamp}"):
                st.write(f"**User:** {entry['user_input']}")
                st.write(f"**Assistant:** {entry['response']}")
                
                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button(f"🔊 Play Audio {i}", key=f"play_text_{i}"):
                        generate_and_play_audio(entry['response'])
        
        elif entry['type'] == 'voice' and show_voice:
            with st.expander(f"🎤 Voice Message - {timestamp}"):
                st.write(f"**Recognized Speech:** {entry['user_input']}")
                st.write(f"**Assistant:** {entry['response']}")
                
                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button(f"🔊 Play Audio {i}", key=f"play_voice_{i}"):
                        generate_and_play_audio(entry['response'])
        
        elif entry['type'] == 'image_analysis' and show_images:
            with st.expander(f"📷 Image Analysis - {timestamp}"):
                st.write(f"**Analysis:** {entry['image_analysis']['description']}")
                if entry['image_analysis']['recommendations']:
                    st.write("**Recommendations:**")
                    for rec in entry['image_analysis']['recommendations']:
                        st.write(f"• {rec}")
                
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
