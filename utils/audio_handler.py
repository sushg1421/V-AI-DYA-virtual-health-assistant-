import os
import io
import tempfile
from gtts import gTTS
import speech_recognition as sr
import streamlit as st
from pydub import AudioSegment
import base64

class AudioHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone() if self._check_microphone_available() else None
    
    def _check_microphone_available(self):
        """Check if microphone is available"""
        try:
            sr.Microphone.list_microphone_names()
            return True
        except:
            return False
    
    def text_to_speech(self, text, language='en', slow=False):
        """Convert text to speech using gTTS"""
        try:
            # Language mapping for gTTS
            lang_map = {
                'en': 'en',
                'hi': 'hi',
                'kn': 'kn',
                'ta': 'ta'
            }
            
            gtts_lang = lang_map.get(language, 'en')
            
            # Create gTTS object
            tts = gTTS(text=text, lang=gtts_lang, slow=slow)
            
            # Save to bytes buffer
            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)
            
            return audio_buffer.getvalue()
            
        except Exception as e:
            st.error(f"Text-to-speech error: {str(e)}")
            return None
    
    def speech_to_text(self, language='en', timeout=5):
        """Convert speech to text using speech recognition"""
        if not self.microphone:
            raise Exception("Microphone not available")
        
        try:
            # Language mapping for speech recognition
            lang_map = {
                'en': 'en-US',
                'hi': 'hi-IN',
                'kn': 'kn-IN',
                'ta': 'ta-IN'
            }
            
            recognition_lang = lang_map.get(language, 'en-US')
            
            with self.microphone as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # Listen for audio input
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=10)
            
            # Try Google Web Speech API first, then fall back to other methods
            try:
                text = self.recognizer.recognize_google(audio, language=recognition_lang)
                return text
            except sr.UnknownValueError:
                # Try with default language as fallback
                text = self.recognizer.recognize_google(audio)
                return text
            except sr.RequestError:
                # If Google API fails, try offline recognition
                try:
                    text = self.recognizer.recognize_sphinx(audio)
                    return text
                except:
                    return None
                    
        except Exception as e:
            raise Exception(f"Speech recognition failed: {str(e)}")
    
    def process_audio_file(self, file_path, language='en'):
        """Process uploaded audio file for speech recognition"""
        try:
            # Use speech recognition on the file
            with sr.AudioFile(file_path) as source:
                audio = self.recognizer.record(source)
            
            # Language mapping
            lang_map = {
                'en': 'en-US',
                'hi': 'hi-IN',
                'kn': 'kn-IN',
                'ta': 'ta-IN'
            }
            
            recognition_lang = lang_map.get(language, 'en-US')
            
            try:
                text = self.recognizer.recognize_google(audio, language=recognition_lang)
                return text
            except sr.UnknownValueError:
                text = self.recognizer.recognize_google(audio)
                return text
            except sr.RequestError:
                try:
                    text = self.recognizer.recognize_sphinx(audio)
                    return text
                except:
                    return None
                    
        except Exception as e:
            raise Exception(f"Audio file processing failed: {str(e)}")
    
    def adjust_audio_speed(self, audio_data, speed=1.0):
        """Adjust playback speed of audio"""
        try:
            # Convert bytes to AudioSegment
            audio = AudioSegment.from_mp3(io.BytesIO(audio_data))
            
            # Change speed
            if speed != 1.0:
                # Speed up or slow down
                audio = audio.speedup(playback_speed=speed)
            
            # Convert back to bytes
            output_buffer = io.BytesIO()
            audio.export(output_buffer, format="mp3")
            output_buffer.seek(0)
            
            return output_buffer.getvalue()
            
        except Exception as e:
            st.error(f"Audio speed adjustment error: {str(e)}")
            return audio_data
    
    def get_audio_duration(self, audio_data):
        """Get duration of audio in seconds"""
        try:
            audio = AudioSegment.from_mp3(io.BytesIO(audio_data))
            return len(audio) / 1000.0  # Convert milliseconds to seconds
        except:
            return 0
    
    def create_audio_player_html(self, audio_data, autoplay=True, controls=True):
        """Create HTML audio player"""
        try:
            audio_base64 = base64.b64encode(audio_data).decode()
            autoplay_attr = "autoplay" if autoplay else ""
            controls_attr = "controls" if controls else ""
            
            html = f"""
            <audio {autoplay_attr} {controls_attr} style="width: 100%;">
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
                Your browser does not support the audio element.
            </audio>
            """
            return html
        except Exception as e:
            st.error(f"Audio player creation error: {str(e)}")
            return ""
