import random
import time
from functools import lru_cache
from data.symptom_database import SYMPTOM_DATABASE, HEALTH_RESPONSES, KANNADA_RESPONSES
from utils.language_handler import LanguageHandler

class HealthAssistant:
    def __init__(self):
        self.language_handler = LanguageHandler()
        self.conversation_context = []
        # Cache for frequently used responses
        self.response_cache = {}
        # Pre-compiled keyword sets for faster matching
        self._compile_keywords()
        
        # Common health keywords for different languages (optimized sets)
        self.health_keywords = {
            'en': set(['pain', 'hurt', 'ache', 'fever', 'cold', 'cough', 'headache', 'stomach', 'nausea', 'dizzy', 'tired', 'fatigue']),
            'hi': set(['दर्द', 'बुखार', 'सर्दी', 'खांसी', 'सिरदर्द', 'पेट', 'मतली', 'चक्कर', 'थकान']),
            'kn': set(['ನೋವು', 'ಜ್ವರ', 'ಶೀತ', 'ಕೆಮ್ಮು', 'ತಲೆನೋವು', 'ಹೊಟ್ಟೆ', 'ವಾಕರಿಕೆ', 'ತಲೆಸುತ್ತು', 'ಆಯಾಸ']),
            'ta': set(['வலி', 'காய்ச்சல்', 'சளி', 'இருமல்', 'தலைவலி', 'வயிற்று', 'குமட்டல்', 'தலைசுற்றல்', 'சோர்வு'])
        }
    
    def _compile_keywords(self):
        """Pre-compile keywords for faster symptom matching"""
        self.compiled_symptoms = {}
        for symptom, info in SYMPTOM_DATABASE.items():
            self.compiled_symptoms[symptom] = set(info['keywords'])
    
    @lru_cache(maxsize=100)
    def _get_cached_translation(self, text, source_lang, target_lang):
        """Cache translations for frequently used phrases"""
        return self.language_handler.translate_text(text, source_lang, target_lang)
    
    def get_response(self, user_input, language='en'):
        """Generate health assistant response based on user input"""
        try:
            # Detect if input is in a different language and translate if needed
            detected_lang = self.language_handler.detect_language(user_input)
            
            # Translate to English for processing if needed
            if detected_lang != 'en':
                english_input = self.language_handler.translate_text(user_input, detected_lang, 'en')
            else:
                english_input = user_input
            
            # Analyze input and generate response
            response = self._analyze_and_respond(english_input.lower(), user_input)
            
            # Always translate response to target language if not English
            if language != 'en' and language in self.language_handler.supported_languages:
                try:
                    # Special handling for Kannada
                    if language == 'kn':
                        # Try translation first
                        translated_response = self.language_handler.translate_text(response, 'en', 'kn')
                        if translated_response and translated_response.strip() and translated_response != response:
                            return translated_response
                        else:
                            # Use fallback Kannada responses
                            response_type = 'greeting' if any(greeting in response.lower() for greeting in ['hello', 'hi', 'greetings']) else 'general_health'
                            return self._get_kannada_fallback_response(response_type)
                    else:
                        # Handle other languages
                        translated_response = self.language_handler.translate_text(response, 'en', language)
                        if translated_response and translated_response.strip() and translated_response != response:
                            return translated_response
                        else:
                            return f"[Response in English] {response}"
                except Exception as e:
                    # For Kannada, use fallback instead of error message
                    if language == 'kn':
                        return self._get_kannada_fallback_response('general_health')
                    else:
                        return f"[Translation error - showing in English] {response}"
            
            return response
            
        except Exception as e:
            # Fallback response
            error_responses = {
                'en': "I'm sorry, I encountered an error processing your request. Please try rephrasing your question or consult with a healthcare professional.",
                'hi': "मुझे खुशी है, मुझे आपके अनुरोध को संसाधित करने में त्रुटि का सामना करना पड़ा। कृपया अपने प्रश्न को दोबारा लिखने की कोशिश करें या स्वास्थ्य देखभाल पेशेवर से सलाह लें।",
                'kn': "ಕ್ಷಮಿಸಿ, ನಿಮ್ಮ ವಿನಂತಿಯನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವಲ್ಲಿ ನಾನು ದೋಷವನ್ನು ಎದುರಿಸಿದೆ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ಪ್ರಶ್ನೆಯನ್ನು ಮರುಹೊಂದಿಸಲು ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ಆರೋಗ್ಯ ವೃತ್ತಿಪರರೊಂದಿಗೆ ಸಮಾಲೋಚಿಸಿ।",
                'ta': "மன்னிக்கவும், உங்கள் கோரிக்கையை செயலாக்குவதில் நான் ஒரு பிழையை எதிர்கொண்டேன். தயவுசெய்து உங்கள் கேள்வியை மறுபரிசீலனை செய்யவும் அல்லது சுகாதார நிபுணரை அணுகவும்."
            }
            return error_responses.get(language, error_responses['en'])
    
    def _analyze_and_respond(self, processed_input, original_input):
        """Analyze user input and generate appropriate health response"""
        
        # Check for greetings
        greetings = ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening', 'namaste', 'vanakkam']
        if any(greeting in processed_input for greeting in greetings):
            return self._get_greeting_response()
        
        # Check for emergency keywords
        emergency_keywords = ['emergency', 'urgent', 'severe', 'chest pain', 'difficulty breathing', 'unconscious', 'bleeding heavily']
        if any(keyword in processed_input for keyword in emergency_keywords):
            return self._get_emergency_response()
        
        # Check for specific symptoms
        symptom_response = self._check_symptoms(processed_input)
        if symptom_response:
            return symptom_response
        
        # Check for general health questions
        health_question_response = self._check_health_questions(processed_input)
        if health_question_response:
            return health_question_response
        
        # Check for medication-related questions
        if any(word in processed_input for word in ['medicine', 'medication', 'drug', 'prescription', 'tablet', 'pill']):
            return self._get_medication_response()
        
        # Check for mental health keywords
        mental_health_keywords = ['stress', 'anxiety', 'depression', 'sad', 'worried', 'panic', 'mental health']
        if any(keyword in processed_input for keyword in mental_health_keywords):
            return self._get_mental_health_response()
        
        # Default response for unrecognized input
        return self._get_default_response()
    
    def _check_symptoms(self, user_input):
        """Optimized symptom checking with pre-compiled keywords"""
        input_words = set(user_input.lower().split())
        
        # Fast matching using set intersection
        for symptom, keyword_set in self.compiled_symptoms.items():
            if keyword_set.intersection(input_words) or any(keyword in user_input for keyword in keyword_set):
                info = SYMPTOM_DATABASE[symptom]
                response = f"I understand you're experiencing {symptom}. "
                response += info['description'] + " "
                
                if info['recommendations']:
                    response += "Here are some general recommendations: "
                    response += " • ".join(info['recommendations']) + " "
                
                response += info['warning']
                return response
        
        return None
    
    def _check_health_questions(self, user_input):
        """Check for general health questions"""
        for category, responses in HEALTH_RESPONSES.items():
            if any(keyword in user_input for keyword in responses['keywords']):
                response = random.choice(responses['responses'])
                return response + " " + responses.get('disclaimer', '')
        
        return None
    
    def _get_greeting_response(self):
        """Generate greeting response with Kannada fallback"""
        greetings = [
            "Hello! I'm V-AI-DYA, your virtual health assistant. How can I help you with your health concerns today?",
            "Hi there! I'm here to assist you with health-related questions and information. What would you like to know?",
            "Greetings! I'm your AI health companion, ready to provide health information and guidance. How may I assist you?"
        ]
        
        greeting = random.choice(greetings)
        disclaimer = " Please remember that I provide general health information and cannot replace professional medical advice."
        
        return greeting + disclaimer
    
    def _get_emergency_response(self):
        """Generate emergency response"""
        return (
            "⚠️ MEDICAL EMERGENCY ALERT ⚠️\n\n"
            "If this is a medical emergency, please:\n"
            "• Call emergency services immediately (108 in India, 911 in US)\n"
            "• Seek immediate medical attention at the nearest hospital\n"
            "• Do not delay seeking professional medical help\n\n"
            "For chest pain, difficulty breathing, severe bleeding, or loss of consciousness, "
            "immediate medical intervention is critical. This AI assistant cannot provide "
            "emergency medical treatment."
        )
    
    def _get_medication_response(self):
        """Generate medication-related response"""
        responses = [
            "I can provide general information about medications, but I cannot prescribe or recommend specific drugs. "
            "Always consult with a licensed physician or pharmacist for medication advice. "
            "Never start, stop, or change medications without professional medical guidance.",
            
            "Medication management is crucial for your health. Please ensure you: "
            "• Take medications as prescribed by your doctor "
            "• Keep track of your medication schedule "
            "• Report any side effects to your healthcare provider "
            "• Never share medications with others "
            "For specific medication questions, consult your doctor or pharmacist."
        ]
        
        return random.choice(responses)
    
    def _get_mental_health_response(self):
        """Generate mental health support response"""
        return (
            "Mental health is just as important as physical health. If you're experiencing stress, anxiety, "
            "or other mental health concerns, please know that help is available. "
            "Consider speaking with a mental health professional, counselor, or your primary care physician. "
            "In India, you can also contact mental health helplines: "
            "• Vandrevala Foundation: 9999666555 "
            "• AASRA: 022-27546669 "
            "Remember, seeking help is a sign of strength, not weakness."
        )
    
    def _get_default_response(self):
        """Generate default response for unrecognized input"""
        responses = [
            "I'd like to help you with your health question. Could you please provide more specific details about your symptoms or concern?",
            
            "I'm here to assist with health-related information. Please describe your symptoms or ask a specific health question so I can better help you.",
            
            "To provide you with the most relevant health information, could you tell me more about what you're experiencing? "
            "For example, any symptoms, pain, or specific health concerns you have.",
            
            "I can help with various health topics including symptoms, general wellness, and health information. "
            "What specific health concern would you like to discuss?"
        ]
        
        response = random.choice(responses)
        disclaimer = (
            "\n\nRemember: This information is for educational purposes only and should not replace "
            "professional medical advice, diagnosis, or treatment."
        )
        
        return response + disclaimer
    
    def _get_kannada_fallback_response(self, response_type='general_health'):
        """Get fallback Kannada response when translation fails"""
        if response_type == 'greeting':
            return random.choice(KANNADA_RESPONSES['greeting']) + ' ' + KANNADA_RESPONSES['disclaimer']
        else:
            return random.choice(KANNADA_RESPONSES['general_health']) + ' ' + KANNADA_RESPONSES['disclaimer']
    
    def get_health_tips(self, category="general"):
        """Get health tips by category"""
        tips = {
            'general': [
                "Stay hydrated by drinking 8-10 glasses of water daily",
                "Get 7-9 hours of quality sleep each night",
                "Exercise for at least 30 minutes most days of the week",
                "Eat a balanced diet with plenty of fruits and vegetables",
                "Practice good hygiene by washing hands frequently"
            ],
            'nutrition': [
                "Include a variety of colorful fruits and vegetables in your diet",
                "Choose whole grains over refined grains",
                "Limit processed foods and added sugars",
                "Include healthy fats like nuts, seeds, and olive oil",
                "Stay hydrated and limit sugary beverages"
            ],
            'exercise': [
                "Start with light exercises if you're a beginner",
                "Include both cardio and strength training",
                "Take breaks to stretch during long periods of sitting",
                "Find activities you enjoy to stay motivated",
                "Listen to your body and rest when needed"
            ]
        }
        
        return random.choice(tips.get(category, tips['general']))
