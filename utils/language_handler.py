from googletrans import Translator
from langdetect import detect
import streamlit as st

class LanguageHandler:
    def __init__(self):
        self.translator = Translator()
        
        # Language mappings
        self.language_names = {
            'en': 'English',
            'hi': 'Hindi',
            'kn': 'Kannada',
            'ta': 'Tamil',
            'te': 'Telugu',
            'ml': 'Malayalam',
            'ur': 'Urdu',
            'bn': 'Bengali',
            'mr': 'Marathi',
            'gu': 'Gujarati'
        }
        
        # Supported languages for the application
        self.supported_languages = ['en', 'hi', 'kn', 'ta']
        
        # Common medical terms translation mapping
        self.medical_terms = {
            'en': {
                'pain': 'pain', 'fever': 'fever', 'headache': 'headache',
                'nausea': 'nausea', 'cough': 'cough', 'cold': 'cold'
            },
            'hi': {
                'pain': 'दर्द', 'fever': 'बुखार', 'headache': 'सिरदर्द',
                'nausea': 'मतली', 'cough': 'खांसी', 'cold': 'सर्दी'
            },
            'kn': {
                'pain': 'ನೋವು', 'fever': 'ಜ್ವರ', 'headache': 'ತಲೆನೋವು',
                'nausea': 'ವಾಕರಿಕೆ', 'cough': 'ಕೆಮ್ಮು', 'cold': 'ಶೀತ'
            },
            'ta': {
                'pain': 'வலி', 'fever': 'காய்ச்சல்', 'headache': 'தலைவலி',
                'nausea': 'குமட்டல்', 'cough': 'இருமல்', 'cold': 'சளி'
            }
        }
    
    def detect_language(self, text):
        """Detect the language of the input text"""
        try:
            if not text or not text.strip():
                return 'en'  # Default to English for empty input
            
            detected = detect(text)
            
            # Map detected language to supported languages
            if detected in self.supported_languages:
                return detected
            elif detected in ['hi-IN', 'hi-Latn']:
                return 'hi'
            elif detected in ['kn-IN']:
                return 'kn'
            elif detected in ['ta-IN']:
                return 'ta'
            else:
                return 'en'  # Default to English for unsupported languages
                
        except Exception as e:
            st.error(f"Language detection error: {str(e)}")
            return 'en'  # Default to English if detection fails
    
    def translate_text(self, text, source_lang, target_lang):
        """Translate text from source language to target language"""
        try:
            if not text or not text.strip():
                return text
            
            if source_lang == target_lang:
                return text
            
            # Use Google Translator
            result = self.translator.translate(text, src=source_lang, dest=target_lang)
            return result.text
            
        except Exception as e:
            st.error(f"Translation error: {str(e)}")
            return text  # Return original text if translation fails
    
    def get_language_name(self, lang_code):
        """Get the full name of a language from its code"""
        return self.language_names.get(lang_code, lang_code.upper())
    
    def translate_medical_term(self, term, target_lang):
        """Translate specific medical terms with better accuracy"""
        try:
            # First check if we have a direct mapping
            if target_lang in self.medical_terms:
                medical_dict = self.medical_terms[target_lang]
                if term.lower() in medical_dict:
                    return medical_dict[term.lower()]
            
            # Fall back to general translation
            return self.translate_text(term, 'en', target_lang)
            
        except Exception as e:
            st.error(f"Medical term translation error: {str(e)}")
            return term
    
    def get_supported_languages(self):
        """Get list of supported languages with their names"""
        return {lang: self.get_language_name(lang) for lang in self.supported_languages}
    
    def is_supported_language(self, lang_code):
        """Check if a language is supported by the application"""
        return lang_code in self.supported_languages
    
    def get_rtl_languages(self):
        """Get list of right-to-left languages"""
        return ['ur', 'ar', 'fa', 'he']  # Urdu, Arabic, Persian, Hebrew
    
    def is_rtl_language(self, lang_code):
        """Check if a language is right-to-left"""
        return lang_code in self.get_rtl_languages()
    
    def format_text_for_language(self, text, lang_code):
        """Format text appropriately for the given language"""
        try:
            if self.is_rtl_language(lang_code):
                # Add RTL formatting for right-to-left languages
                return f'<div dir="rtl">{text}</div>'
            else:
                # Default left-to-right formatting
                return f'<div dir="ltr">{text}</div>'
        except:
            return text
    
    def get_language_specific_greetings(self, lang_code):
        """Get appropriate greetings for different languages"""
        greetings = {
            'en': ['Hello', 'Hi', 'Good morning', 'Good afternoon', 'Good evening'],
            'hi': ['नमस्ते', 'नमस्कार', 'आदाब', 'सुप्रभात', 'शुभ संध्या'],
            'kn': ['ನಮಸ್ಕಾರ', 'ವಂದನೆಗಳು', 'ಶುಭೋದಯ', 'ಶುಭ ಸಂಜೆ'],
            'ta': ['வணக்கம்', 'நமஸ்காரம்', 'காலை வணக்கம்', 'மாலை வணக்கم்']
        }
        return greetings.get(lang_code, greetings['en'])
    
    def get_language_specific_farewells(self, lang_code):
        """Get appropriate farewells for different languages"""
        farewells = {
            'en': ['Goodbye', 'Take care', 'Stay healthy', 'See you later'],
            'hi': ['अलविदा', 'ध्यान रखें', 'स्वस्थ रहें', 'फिर मिलेंगे'],
            'kn': ['ವಿದಾಯ', 'ಕಾಳಜಿ ವಹಿಸಿ', 'ಆರೋಗ್ಯವಾಗಿರಿ', 'ಮರಳಿ ಭೇಟಿಯಾಗೋಣ'],
            'ta': ['வിடை', 'கவனமாக இருங்கள்', 'ஆரோக்கியமாக இருங்கள்', 'மீண்டும் சந்திப்போம்']
        }
        return farewells.get(lang_code, farewells['en'])
    
    def enhance_translation_context(self, text, context="medical"):
        """Add context to improve translation accuracy"""
        context_prefixes = {
            'medical': 'Medical context: ',
            'symptom': 'Health symptom: ',
            'emergency': 'Medical emergency: ',
            'general': 'General health: '
        }
        
        prefix = context_prefixes.get(context, '')
        return prefix + text if prefix else text
