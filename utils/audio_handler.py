import os
import io
import tempfile
from functools import lru_cache
import hashlib
from gtts import gTTS
import speech_recognition as sr
import streamlit as st
from pydub import AudioSegment
import base64

class AudioHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone() if self._check_microphone_available() else None
        # Audio cache for faster responses
        self.audio_cache = {}
        # Optimize recognizer settings for better accuracy
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
    
    def _check_microphone_available(self):
        """Check if microphone is available"""
        try:
            sr.Microphone.list_microphone_names()
            return True
        except:
            return False
    
    def _generate_cache_key(self, text, language, slow=False):
        """Generate cache key for audio content"""
        content = f"{text}_{language}_{slow}"
        return hashlib.md5(content.encode()).hexdigest()
    
    def text_to_speech(self, text, language='en', slow=False):
        """Convert text to speech using gTTS with caching"""
        try:
            # Check cache first
            cache_key = self._generate_cache_key(text, language, slow)
            if cache_key in self.audio_cache:
                return self.audio_cache[cache_key]
            
            # Language mapping for gTTS
            lang_map = {
                'en': 'en',
                'hi': 'hi',
                'kn': 'kn',
                'ta': 'ta'
            }
            
            gtts_lang = lang_map.get(language, 'en')
            
            # Create gTTS object with optimized settings
            tts = gTTS(text=text, lang=gtts_lang, slow=slow, tld='com')
            
            # Save to bytes buffer
            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)
            
            audio_data = audio_buffer.getvalue()
            
            # Cache the result (limit cache size)
            if len(self.audio_cache) < 50:  # Prevent excessive memory usage
                self.audio_cache[cache_key] = audio_data
            
            return audio_data
            
        except Exception as e:
            st.error(f"Text-to-speech error: {str(e)}")
            return None
    
    def speech_to_text(self, language='en', timeout=5):
        """Optimized speech to text with better accuracy"""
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
                # Optimized ambient noise adjustment
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen for audio input with optimized settings
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
            
            # Multiple recognition attempts for better accuracy
            recognition_attempts = [
                (self.recognizer.recognize_google, {'language': recognition_lang}),
                (self.recognizer.recognize_google, {}),  # Default language fallback
            ]
            
            for recognize_func, kwargs in recognition_attempts:
                try:
                    text = recognize_func(audio, **kwargs)
                    if text.strip():  # Only return non-empty results
                        return text
                except (sr.UnknownValueError, sr.RequestError):
                    continue
            
            return None
                    
        except Exception as e:
            raise Exception(f"Speech recognition failed: {str(e)}")
    
    def process_audio_file(self, file_path, language='en'):
        """Optimized audio file processing"""
        try:
            # Convert and optimize audio file first
            audio_segment = AudioSegment.from_file(file_path)
            
            # Optimize audio for speech recognition
            audio_segment = audio_segment.set_frame_rate(16000)  # Standard rate
            audio_segment = audio_segment.set_channels(1)  # Mono
            
            # Export optimized audio to temporary file
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
                audio_segment.export(tmp_file.name, format="wav")
                optimized_path = tmp_file.name
            
            try:
                # Use optimized audio for recognition
                with sr.AudioFile(optimized_path) as source:
                    audio = self.recognizer.record(source)
                
                # Language mapping
                lang_map = {
                    'en': 'en-US',
                    'hi': 'hi-IN',
                    'kn': 'kn-IN',
                    'ta': 'ta-IN'
                }
                
                recognition_lang = lang_map.get(language, 'en-US')
                
                # Multiple attempts for better accuracy
                for attempt_lang in [recognition_lang, 'en-US']:
                    try:
                        text = self.recognizer.recognize_google(audio, language=attempt_lang)
                        if text.strip():
                            return text
                    except (sr.UnknownValueError, sr.RequestError):
                        continue
                
                return None
            
            finally:
                # Clean up temporary file
                if os.path.exists(optimized_path):
                    os.unlink(optimized_path)
                    
        except Exception as e:
            raise Exception(f"Audio file processing failed: {str(e)}")
    
    @lru_cache(maxsize=20)
    def adjust_audio_speed(self, audio_data_hash, speed=1.0):
        """Cached audio speed adjustment"""
        return self._adjust_audio_speed_internal(audio_data_hash, speed)
    
    def _adjust_audio_speed_internal(self, audio_data, speed=1.0):
        """Internal method for audio speed adjustment"""
        try:
            # Convert bytes to AudioSegment
            audio = AudioSegment.from_mp3(io.BytesIO(audio_data))
            
            # Change speed with optimized settings
            if speed != 1.0:
                audio = audio.speedup(playback_speed=speed)
            
            # Convert back to bytes with optimized quality
            output_buffer = io.BytesIO()
            audio.export(output_buffer, format="mp3", bitrate="128k")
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
        """Create optimized HTML audio player"""
        try:
            audio_base64 = base64.b64encode(audio_data).decode()
            autoplay_attr = "autoplay" if autoplay else ""
            controls_attr = "controls" if controls else ""
            
            # Add preload for faster playback
            html = f"""
            <audio {autoplay_attr} {controls_attr} preload="metadata" style="width: 100%; height: 40px;">
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
                <source src="data:audio/wav;base64,{audio_base64}" type="audio/wav">
                Your browser does not support the audio element.
            </audio>
            """
            return html
        except Exception as e:
            st.error(f"Audio player creation error: {str(e)}")
            return ""
