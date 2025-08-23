"""
Symptom database and health responses for the AI health assistant
Contains common symptoms, their descriptions, recommendations, and warnings
"""

SYMPTOM_DATABASE = {
    'headache': {
        'keywords': ['headache', 'head pain', 'migraine', 'head ache', 'सिरदर्द', 'ತಲೆನೋವು', 'தலைவலி'],
        'description': 'Headaches are common and can have various causes including stress, dehydration, eye strain, or underlying medical conditions.',
        'recommendations': [
            'Rest in a quiet, dark room',
            'Apply a cold or warm compress to your head or neck',
            'Stay hydrated by drinking plenty of water',
            'Practice relaxation techniques',
            'Consider over-the-counter pain relievers as directed',
            'Maintain regular sleep schedule'
        ],
        'warning': 'Seek immediate medical attention if headache is sudden, severe, accompanied by fever, neck stiffness, confusion, vision problems, or follows a head injury.',
        'severity': 'variable'
    },
    
    'fever': {
        'keywords': ['fever', 'high temperature', 'hot', 'chills', 'बुखार', 'ಜ್ವರ', 'காய்ச்சல்'],
        'description': 'Fever is a temporary increase in body temperature, often due to illness. Normal body temperature varies but is typically around 98.6°F (37°C).',
        'recommendations': [
            'Rest and stay hydrated with plenty of fluids',
            'Dress lightly and keep room temperature cool',
            'Use fever-reducing medications as directed',
            'Monitor temperature regularly',
            'Eat light, easily digestible foods',
            'Avoid alcohol and caffeine'
        ],
        'warning': 'Seek immediate medical care for fever above 103°F (39.4°C), fever lasting more than 3 days, or if accompanied by severe symptoms like difficulty breathing, chest pain, or persistent vomiting.',
        'severity': 'moderate'
    },
    
    'cough': {
        'keywords': ['cough', 'coughing', 'throat irritation', 'खांसी', 'ಕೆಮ್ಮು', 'இருமல்'],
        'description': 'Cough is a reflex action to clear airways of mucus and irritants. It can be dry or productive and may indicate various conditions.',
        'recommendations': [
            'Stay hydrated with warm liquids',
            'Use honey to soothe throat (not for children under 1 year)',
            'Avoid irritants like smoke and strong odors',
            'Use a humidifier to moisten air',
            'Sleep with head elevated',
            'Consider throat lozenges for throat irritation'
        ],
        'warning': 'Consult a healthcare provider if cough persists for more than 3 weeks, produces blood, is accompanied by high fever, or causes difficulty breathing.',
        'severity': 'mild_to_moderate'
    },
    
    'stomach_pain': {
        'keywords': ['stomach pain', 'abdominal pain', 'belly pain', 'stomach ache', 'nausea', 'पेट दर्द', 'ಹೊಟ್ಟೆ ನೋವು', 'வயிற்று வலி'],
        'description': 'Abdominal pain can range from mild discomfort to severe pain and may be caused by digestive issues, infections, or other medical conditions.',
        'recommendations': [
            'Rest and avoid solid foods initially',
            'Stay hydrated with clear fluids',
            'Apply gentle heat to the abdomen',
            'Eat bland foods when feeling better (BRAT diet)',
            'Avoid dairy, fatty, or spicy foods',
            'Practice gentle stretching or walking'
        ],
        'warning': 'Seek immediate medical attention for severe, sudden abdominal pain, pain with fever and vomiting, signs of dehydration, or pain that worsens over time.',
        'severity': 'variable'
    },
    
    'fatigue': {
        'keywords': ['tired', 'fatigue', 'exhausted', 'weakness', 'low energy', 'थकान', 'ಆಯಾಸ', 'சோர்வு'],
        'description': 'Fatigue is a feeling of tiredness or exhaustion that can be physical, mental, or both. It may be temporary or chronic.',
        'recommendations': [
            'Ensure adequate sleep (7-9 hours per night)',
            'Maintain regular sleep schedule',
            'Exercise regularly but moderately',
            'Eat a balanced, nutritious diet',
            'Manage stress through relaxation techniques',
            'Stay hydrated throughout the day'
        ],
        'warning': 'Consult a healthcare provider if fatigue is persistent, severe, interferes with daily activities, or is accompanied by other concerning symptoms.',
        'severity': 'mild_to_severe'
    },
    
    'dizziness': {
        'keywords': ['dizzy', 'dizziness', 'lightheaded', 'vertigo', 'spinning', 'चक्कर', 'ತಲೆಸುತ್ತು', 'தலைசுற்றல்'],
        'description': 'Dizziness can involve feeling faint, unsteady, or having a spinning sensation (vertigo). It may be related to inner ear problems, low blood pressure, or other causes.',
        'recommendations': [
            'Sit or lie down immediately when feeling dizzy',
            'Stay hydrated and maintain blood sugar levels',
            'Move slowly when changing positions',
            'Avoid sudden movements',
            'Ensure adequate rest and sleep',
            'Avoid driving or operating machinery when dizzy'
        ],
        'warning': 'Seek immediate medical care if dizziness is accompanied by chest pain, difficulty breathing, severe headache, vision problems, or if it follows a head injury.',
        'severity': 'mild_to_severe'
    },
    
    'sore_throat': {
        'keywords': ['sore throat', 'throat pain', 'throat ache', 'swallowing pain', 'गले में खराश', 'ಗಂಟಲು ನೋವು', 'தொண்டை வலி'],
        'description': 'Sore throat is pain or irritation in the throat that often worsens when swallowing. It can be caused by viral or bacterial infections.',
        'recommendations': [
            'Gargle with warm salt water',
            'Drink warm liquids like tea with honey',
            'Use throat lozenges or hard candy',
            'Stay hydrated with plenty of fluids',
            'Rest your voice by speaking softly',
            'Use a humidifier to moisten air'
        ],
        'warning': 'See a healthcare provider if sore throat is severe, lasts more than a week, is accompanied by high fever, or if you have difficulty swallowing or breathing.',
        'severity': 'mild_to_moderate'
    },
    
    'back_pain': {
        'keywords': ['back pain', 'backache', 'lower back pain', 'spine pain', 'कमर दर्द', 'ಬೆನ್ನು ನೋವು', 'முதுகு வலி'],
        'description': 'Back pain is common and can result from muscle strain, poor posture, injury, or underlying medical conditions affecting the spine.',
        'recommendations': [
            'Apply ice for first 24-48 hours, then heat',
            'Rest but avoid prolonged bed rest',
            'Practice gentle stretching exercises',
            'Maintain good posture when sitting and standing',
            'Use supportive mattress and pillows',
            'Consider over-the-counter pain relievers as directed'
        ],
        'warning': 'Seek immediate medical attention if back pain follows an injury, is accompanied by numbness or weakness in legs, or causes loss of bladder or bowel control.',
        'severity': 'mild_to_severe'
    }
}

HEALTH_RESPONSES = {
    'nutrition': {
        'keywords': ['diet', 'food', 'nutrition', 'eating', 'vitamins', 'healthy eating', 'आहार', 'ಆಹಾರ', 'உணவு'],
        'responses': [
            "A balanced diet includes plenty of fruits and vegetables, whole grains, lean proteins, and healthy fats. Stay hydrated and limit processed foods and added sugars.",
            "Focus on eating a variety of colorful fruits and vegetables, choose whole grains over refined ones, and include sources of healthy fats like nuts and olive oil.",
            "Good nutrition supports overall health. Aim for regular meals, portion control, and including all food groups in appropriate proportions."
        ],
        'disclaimer': "Consult a registered dietitian for personalized nutritional advice, especially if you have specific health conditions."
    },
    
    'exercise': {
        'keywords': ['exercise', 'workout', 'physical activity', 'fitness', 'gym', 'running', 'व्यायाम', 'ವ್ಯಾಯಾಮ', 'உடற்பயிற்சி'],
        'responses': [
            "Regular physical activity is important for overall health. Aim for at least 150 minutes of moderate exercise per week, including both cardio and strength training.",
            "Start slowly if you're new to exercise. Walking, swimming, and cycling are excellent low-impact activities. Always warm up before and cool down after exercise.",
            "Exercise benefits both physical and mental health. Choose activities you enjoy to stay motivated and make it a sustainable habit."
        ],
        'disclaimer': "Consult your healthcare provider before starting a new exercise program, especially if you have health conditions or have been inactive."
    },
    
    'sleep': {
        'keywords': ['sleep', 'insomnia', 'tired', 'rest', 'sleeping problems', 'नींद', 'ನಿದ್ರೆ', 'தூக்கம்'],
        'responses': [
            "Good sleep is essential for health. Aim for 7-9 hours per night. Maintain a regular sleep schedule and create a comfortable sleep environment.",
            "Improve sleep quality by avoiding screens before bedtime, keeping your bedroom cool and dark, and establishing a relaxing bedtime routine.",
            "If you have trouble sleeping, avoid caffeine late in the day, limit daytime naps, and try relaxation techniques before bed."
        ],
        'disclaimer': "Persistent sleep problems may require medical evaluation. Consult a healthcare provider if sleep issues continue."
    },
    
    'stress': {
        'keywords': ['stress', 'anxiety', 'worried', 'nervous', 'mental health', 'तनाव', 'ಒತ್ತಡ', 'மன அழுத்தம்'],
        'responses': [
            "Managing stress is important for overall health. Try relaxation techniques like deep breathing, meditation, or yoga. Regular exercise and adequate sleep also help.",
            "Stress is normal, but chronic stress can affect your health. Consider talking to friends, family, or a counselor. Practice time management and prioritize self-care.",
            "Identify your stress triggers and develop healthy coping strategies. This might include regular physical activity, hobbies, or spending time in nature."
        ],
        'disclaimer': "If stress or anxiety significantly impacts your daily life, consider speaking with a mental health professional."
    },
    
    'weight_management': {
        'keywords': ['weight', 'obesity', 'overweight', 'lose weight', 'gain weight', 'वजन', 'ತೂಕ', 'எடை'],
        'responses': [
            "Healthy weight management involves a combination of balanced nutrition and regular physical activity. Aim for gradual, sustainable changes rather than quick fixes.",
            "Focus on creating healthy habits rather than just the number on the scale. This includes eating nutritious foods, staying active, and getting adequate sleep.",
            "Weight management is individual and depends on many factors. A sustainable approach includes lifestyle changes that you can maintain long-term."
        ],
        'disclaimer': "Consult healthcare providers or registered dietitians for personalized weight management advice, especially if you have underlying health conditions."
    },
    
    'preventive_care': {
        'keywords': ['prevention', 'checkup', 'screening', 'vaccines', 'preventive care', 'बचाव', 'ತಡೆಗಟ್ಟುವಿಕೆ', 'தடுப்பு'],
        'responses': [
            "Preventive care is key to maintaining good health. This includes regular checkups, appropriate screenings, vaccinations, and healthy lifestyle choices.",
            "Stay up to date with recommended health screenings based on your age and risk factors. Regular preventive care can help detect issues early.",
            "Preventive measures include vaccinations, regular exercise, healthy diet, not smoking, limiting alcohol, and managing stress."
        ],
        'disclaimer': "Discuss appropriate preventive care measures with your healthcare provider based on your individual health profile and risk factors."
    }
}

# Kannada health responses as fallback
KANNADA_RESPONSES = {
    'greeting': [
        'ನಮಸ್ಕಾರ! ನಾನು V-AI-DYA, ನಿಮ್ಮ ವರ್ಚುವಲ್ ಆರೋಗ್ಯ ಸಹಾಯಕ. ನಿಮ್ಮ ಆರೋಗ್ಯ ಸಮಸ್ಯೆಗಳಿಗೆ ನಾನು ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು?',
        'ನಮಸ್ಕಾರ! ನಾನು ಇಲ್ಲಿ ಆರೋಗ್ಯ ಸಂಬಂಧಿತ ಪ್ರಶ್ನೆಗಳು ಮತ್ತು ಮಾಹಿತಿಗೆ ಸಹಾಯ ಮಾಡಲು ಇದ್ದೇನೆ. ನೀವು ಏನು ತಿಳಿಯಲು ಬಯಸುತ್ತೀರಿ?'
    ],
    'general_health': [
        'ನಿಮ್ಮ ಆರೋಗ್ಯದ ಬಗ್ಗೆ ಹೆಚ್ಚಿನ ವಿವರಗಳನ್ನು ನೀಡಿ. ನೀವು ಯಾವ ಲಕ್ಷಣಗಳನ್ನು ಅನುಭವಿಸುತ್ತಿದ್ದೀರಿ?',
        'ದಯವಿಟ್ಟು ನಿಮ್ಮ ಸಮಸ್ಯೆಯ ಬಗ್ಗೆ ಹೆಚ್ಚು ಮಾಹಿತಿ ನೀಡಿ ಇದರಿಂದ ನಾನು ಉತ್ತಮ ಸಹಾಯ ಮಾಡಬಹುದು.'
    ],
    'disclaimer': 'ಮುಖ್ಯ ಎಚ್ಚರಿಕೆ: ಈ ಮಾಹಿತಿ ಕೇವಲ ಶೈಕ್ಷಣಿಕ ಉದ್ದೇಶಗಳಿಗಾಗಿ ಮಾತ್ರ. ವೃತ್ತಿಪರ ವೈದ್ಯಕೀಯ ಸಲಹೆ, ರೋಗನಿರ್ಣಯ ಅಥವಾ ಚಿಕಿತ್ಸೆಯನ್ನು ಬದಲಾಯಿಸಲು ಉದ್ದೇಶಿತವಲ್ಲ. ಯಾವಾಗಲೂ ಅರ್ಹ ಆರೋಗ್ಯ ವೃತ್ತಿಪರರ ಸಲಹೆ ಪಡೆಯಿರಿ.'
}

# Emergency symptoms that require immediate medical attention
EMERGENCY_SYMPTOMS = {
    'keywords': [
        'chest pain', 'difficulty breathing', 'shortness of breath', 'unconscious', 
        'severe bleeding', 'severe headache', 'stroke symptoms', 'heart attack',
        'severe abdominal pain', 'high fever with stiff neck', 'seizure',
        'सीने में दर्द', 'सांस लेने में कठिनाई', 'गंभीर रक्तस्राव',
        'ಎದೆ ನೋವು', 'ಉಸಿರಾಟದ ತೊಂದರೆ', 'ತೀವ್ರ ರಕ್ತಸ್ರಾವ',
        'மார்பு வலி', 'மூச்சு விடுவதில் சிரமம்', 'கடுமையான இரத்தப்போக்கு'
    ],
    'response': """
🚨 MEDICAL EMERGENCY DETECTED 🚨

Based on your symptoms, this could be a medical emergency. Please:

1. CALL EMERGENCY SERVICES IMMEDIATELY:
   • India: 108
   • USA: 911
   • Europe: 112

2. If you're having chest pain or breathing difficulties:
   • Stop any physical activity
   • Sit upright or in the most comfortable position
   • Loosen tight clothing
   • If prescribed, take nitroglycerin as directed

3. If someone else is unconscious:
   • Check for breathing and pulse
   • Begin CPR if trained and necessary
   • Place in recovery position if breathing

4. For severe bleeding:
   • Apply direct pressure to wound
   • Elevate the injured area if possible
   • Do not remove embedded objects

DO NOT DELAY - SEEK IMMEDIATE PROFESSIONAL MEDICAL HELP
This AI cannot provide emergency medical treatment.
    """
}

# Common health tips categorized by topic
HEALTH_TIPS = {
    'general_wellness': [
        "Drink at least 8 glasses of water daily to stay hydrated",
        "Aim for 7-9 hours of quality sleep each night",
        "Wash your hands frequently to prevent infections",
        "Take breaks from screens every 20 minutes to rest your eyes",
        "Practice good posture when sitting and standing",
        "Include physical activity in your daily routine"
    ],
    
    'nutrition_tips': [
        "Fill half your plate with fruits and vegetables at each meal",
        "Choose whole grains over refined grains when possible",
        "Include a source of protein in every meal",
        "Limit processed foods and added sugars",
        "Eat mindfully and pay attention to portion sizes",
        "Stay hydrated with water rather than sugary drinks"
    ],
    
    'mental_health_tips': [
        "Practice deep breathing exercises to manage stress",
        "Stay connected with friends and family",
        "Set realistic goals and celebrate small achievements",
        "Take time for activities you enjoy",
        "Consider meditation or mindfulness practices",
        "Don't hesitate to seek help when you need it"
    ],
    
    'seasonal_health': [
        "Get a flu vaccine annually as recommended",
        "Dress appropriately for weather conditions",
        "Stay hydrated, especially in hot weather",
        "Use sunscreen when outdoors",
        "Be aware of seasonal allergies and take precautions",
        "Maintain healthy habits year-round"
    ]
}

# Age-specific health recommendations
AGE_SPECIFIC_TIPS = {
    'children': [
        "Ensure children get adequate sleep for their age group",
        "Encourage physical play and outdoor activities",
        "Maintain regular pediatric checkups and vaccinations",
        "Teach good hygiene habits early",
        "Limit screen time and encourage reading",
        "Provide a balanced diet with variety"
    ],
    
    'adults': [
        "Schedule regular health screenings as recommended",
        "Maintain work-life balance to manage stress",
        "Stay physically active with regular exercise",
        "Monitor blood pressure and cholesterol levels",
        "Practice preventive care measures",
        "Build and maintain social connections"
    ],
    
    'seniors': [
        "Stay socially active and engaged",
        "Focus on balance and fall prevention",
        "Maintain regular medical checkups",
        "Keep mind active with learning and puzzles",
        "Ensure proper nutrition and hydration",
        "Manage chronic conditions as directed by healthcare providers"
    ]
}
