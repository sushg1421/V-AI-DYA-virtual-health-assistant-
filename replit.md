# Overview

V-AI-DYA (Virtual Artificial Intelligence Doctor for Your Assistance) is a multilingual health assistant application built with Streamlit. The system provides AI-powered health consultations through text, voice, and image analysis capabilities. It supports multiple Indian languages (English, Hindi, Kannada, Tamil) and offers preliminary health assessments while maintaining strict medical disclaimers to ensure users seek professional medical care when needed.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit-based web application with wide layout configuration
- **User Interface**: Single-page application with sidebar for settings and main area for interactions
- **Session Management**: Streamlit session state for maintaining conversation history, language preferences, and component instances
- **Real-time Interaction**: Support for text input, voice recording, and image upload with immediate processing

## Core Components
- **AudioHandler**: Manages speech-to-text (using speech_recognition library) and text-to-speech (using gTTS) functionality
- **ImageAnalyzer**: Processes medical images using PIL for basic image analysis and symptom assessment
- **HealthAssistant**: Core AI logic for symptom analysis and health recommendations using rule-based pattern matching
- **LanguageHandler**: Multilingual support using Google Translate API and language detection

## Data Layer
- **Symptom Database**: Static knowledge base containing symptom keywords, descriptions, recommendations, and warning signs
- **Medical Disclaimers**: Comprehensive legal disclaimers in multiple languages emphasizing the educational nature of the service
- **Language Mappings**: Translation dictionaries for common medical terms across supported languages

## Safety and Compliance
- **Medical Disclaimers**: Prominent display of limitations and emergency contact information
- **Professional Referral System**: Built-in warnings for serious symptoms requiring immediate medical attention
- **Educational Focus**: Clear positioning as an informational tool rather than diagnostic service

# External Dependencies

## Core Libraries
- **Streamlit**: Web application framework for the user interface
- **PIL (Pillow)**: Image processing and analysis capabilities
- **speech_recognition**: Speech-to-text conversion functionality
- **gtts (Google Text-to-Speech)**: Text-to-speech audio generation
- **pydub**: Audio file manipulation and processing

## Translation Services
- **googletrans**: Google Translate API for multilingual support
- **langdetect**: Automatic language detection for user inputs

## Audio Processing
- **SpeechRecognition**: Microphone input and speech recognition
- **tempfile**: Temporary file handling for audio processing
- **base64**: Audio data encoding for web delivery

## Image Processing
- **numpy**: Numerical operations for image analysis
- **PIL.ImageEnhance**: Image enhancement filters
- **PIL.ImageFilter**: Image filtering capabilities

## System Dependencies
- **io**: In-memory file operations
- **os**: Operating system interface
- **time**: Time-based operations and delays
- **random**: Random response selection