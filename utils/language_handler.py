from googletrans import Translator
from langdetect import detect
from functools import lru_cache
import streamlit as st

class LanguageHandler:
    def __init__(self):
        self.translator = Translator()
        # Initialize with optimized settings
        self._setup_translator()
        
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
        
    def _setup_translator(self):
        """Setup translator with optimized settings"""
        try:
            # Pre-warm translator connection - use synchronous method
            test_result = self.translator.translate('test', dest='en')
            if hasattr(test_result, 'text'):
                pass  # Connection working
        except:
            pass  # Ignore connection errors during setup
        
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
    
    @lru_cache(maxsize=100)
    def detect_language(self, text):
        """Enhanced Kannada language detection"""
        try:
            if not text or not text.strip() or len(text.strip()) < 3:
                return 'en'  # Default to English for empty/short input
            
            # Quick ASCII check for likely English text
            if text.isascii() and all(ord(c) < 128 for c in text[:50]):
                return 'en'
            
            # Enhanced Kannada detection by checking character ranges
            kannada_chars = 0
            devanagari_chars = 0
            tamil_chars = 0
            total_chars = len([c for c in text if c.isalpha()])
            
            for char in text:
                # Kannada Unicode range: 0C80-0CFF
                if '\u0C80' <= char <= '\u0CFF':
                    kannada_chars += 1
                # Devanagari Unicode range: 0900-097F (Hindi)
                elif '\u0900' <= char <= '\u097F':
                    devanagari_chars += 1
                # Tamil Unicode range: 0B80-0BFF
                elif '\u0B80' <= char <= '\u0BFF':
                    tamil_chars += 1
            
            if total_chars > 0:
                if kannada_chars / total_chars > 0.3:
                    return 'kn'
                elif devanagari_chars / total_chars > 0.3:
                    return 'hi'
                elif tamil_chars / total_chars > 0.3:
                    return 'ta'
            
            # Fallback to langdetect
            detected = detect(text)
            
            # Enhanced mapping to supported languages
            language_map = {
                'hi': 'hi', 'hi-in': 'hi', 'hi-latn': 'hi',
                'kn': 'kn', 'kn-in': 'kn', 'kannada': 'kn',
                'ta': 'ta', 'ta-in': 'ta', 'tamil': 'ta',
                'en': 'en', 'english': 'en'
            }
            
            return language_map.get(detected.lower(), 'en')
                
        except Exception as e:
            return 'en'  # Default to English if detection fails
    
    @lru_cache(maxsize=200)
    def translate_text(self, text, source_lang, target_lang):
        """Cached translation for better performance"""
        try:
            if not text or not text.strip():
                return text
            
            if source_lang == target_lang:
                return text
            
            # Batch processing for long text
            if len(text) > 1000:
                return self._translate_long_text(text, source_lang, target_lang)
            
            # Use Google Translator with error handling
            result = self.translator.translate(text, src=source_lang, dest=target_lang)
            return result.text if result.text else text
            
        except Exception as e:
            return text  # Return original text if translation fails
    
    def _translate_long_text(self, text, source_lang, target_lang):
        """Handle long text translation by splitting"""
        try:
            sentences = text.split('. ')
            translated_sentences = []
            
            for sentence in sentences:
                if sentence.strip():
                    translated = self.translator.translate(sentence, src=source_lang, dest=target_lang)
                    translated_sentences.append(translated.text if translated.text else sentence)
            
            return '. '.join(translated_sentences)
        except:
            return text
    
    def get_language_name(self, lang_code):
        """Get the full name of a language from its code"""
        return self.language_names.get(lang_code, lang_code.upper())
    
    @lru_cache(maxsize=50)
    def translate_medical_term(self, term, target_lang):
        """Cached medical term translation"""
        try:
            # First check if we have a direct mapping
            if target_lang in self.medical_terms:
                medical_dict = self.medical_terms[target_lang]
                if term.lower() in medical_dict:
                    return medical_dict[term.lower()]
            
            # Fall back to general translation
            return self.translate_text(term, 'en', target_lang)
            
        except Exception as e:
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
