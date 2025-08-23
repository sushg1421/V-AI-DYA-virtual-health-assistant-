from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
from functools import lru_cache
import hashlib
import streamlit as st
import io

class ImageAnalyzer:
    def __init__(self):
        self.analysis_types = {
            "General Symptom Analysis": self._general_analysis,
            "Skin Condition Check": self._skin_analysis,
            "Wound Assessment": self._wound_analysis,
            "Rash Evaluation": self._rash_analysis
        }
        # Cache for processed images
        self.image_cache = {}
        # Optimized analysis settings
        self.max_image_size = (800, 800)  # Reduce for faster processing
    
    def analyze_medical_image(self, image, analysis_type="General Symptom Analysis"):
        """
        Analyze medical image and provide preliminary assessment
        Note: This is for educational purposes only and not a substitute for professional medical diagnosis
        """
        try:
            # Preprocess image
            processed_image = self._preprocess_image(image)
            
            # Get basic image properties
            image_properties = self._get_image_properties(processed_image)
            
            # Perform specific analysis based on type
            analysis_function = self.analysis_types.get(analysis_type, self._general_analysis)
            analysis_result = analysis_function(processed_image, image_properties)
            
            # Add standard medical disclaimer
            analysis_result['disclaimer'] = (
                "⚠️ IMPORTANT: This analysis is for educational and informational purposes only. "
                "It is not intended as medical advice, diagnosis, or treatment. "
                "Always consult with qualified healthcare professionals for proper medical evaluation."
            )
            
            return analysis_result
            
        except Exception as e:
            return {
                'description': f"Error analyzing image: {str(e)}",
                'recommendations': ["Please try uploading a clearer image"],
                'confidence': 0,
                'disclaimer': "Analysis failed due to technical error."
            }
    
    def _generate_image_hash(self, image):
        """Generate hash for image caching"""
        img_bytes = io.BytesIO()
        image.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        return hashlib.md5(img_bytes.getvalue()).hexdigest()
    
    @lru_cache(maxsize=20)
    def _preprocess_image_cached(self, image_hash):
        """Cached image preprocessing"""
        return self._preprocess_image_internal(image_hash)
    
    def _preprocess_image(self, image):
        """Optimized image preprocessing"""
        try:
            # Generate cache key
            image_hash = self._generate_image_hash(image)
            if image_hash in self.image_cache:
                return self.image_cache[image_hash]
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Aggressive resize for faster processing
            max_size = 600  # Reduced for speed
            if max(image.size) > max_size:
                ratio = max_size / max(image.size)
                new_size = tuple(int(dim * ratio) for dim in image.size)
                image = image.resize(new_size, Image.Resampling.LANCZOS)
            
            # Optimized enhancement
            enhancer = ImageEnhance.Sharpness(image)
            image = enhancer.enhance(1.15)  # Slightly reduced
            
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(1.05)  # Slightly reduced
            
            # Cache result
            if len(self.image_cache) < 10:
                self.image_cache[image_hash] = image
            
            return image
            
        except Exception as e:
            st.error(f"Image preprocessing error: {str(e)}")
            return image
    
    def _get_image_properties(self, image):
        """Optimized image property extraction"""
        try:
            # Convert to numpy array for analysis
            img_array = np.array(image)
            
            # Use smaller sample for faster computation
            if img_array.shape[0] > 300 or img_array.shape[1] > 300:
                step = max(1, min(img_array.shape[0], img_array.shape[1]) // 200)
                img_sample = img_array[::step, ::step]
            else:
                img_sample = img_array
            
            properties = {
                'width': image.size[0],
                'height': image.size[1],
                'channels': len(img_array.shape),
                'mean_brightness': np.mean(img_sample),
                'std_brightness': np.std(img_sample),
                'dominant_colors': self._get_dominant_colors_fast(img_sample),
                'contrast_level': self._calculate_contrast_fast(img_sample),
                'sharpness': self._calculate_sharpness_fast(img_sample)
            }
            
            return properties
            
        except Exception as e:
            return {}
    
    def _get_dominant_colors_fast(self, img_array):
        """Fast dominant color detection"""
        try:
            # Use downsampled image for speed
            if len(img_array.shape) == 3:
                mean_color = np.mean(img_array.reshape(-1, 3), axis=0)
            else:
                mean_color = [np.mean(img_array), np.mean(img_array), np.mean(img_array)]
            
            r, g, b = mean_color
            
            # Fast color categorization
            color_thresholds = {
                'reddish': r > max(g, b) * 1.1,
                'greenish': g > max(r, b) * 1.1,
                'bluish': b > max(r, g) * 1.1,
                'yellowish': r + g > b * 1.3,
                'purplish': r + b > g * 1.3
            }
            
            dominant = next((color for color, condition in color_thresholds.items() if condition), 'neutral')
            
            return {
                'dominant': dominant,
                'rgb_mean': [int(r), int(g), int(b)]
            }
        except:
            return {'dominant': 'unknown', 'rgb_mean': [128, 128, 128]}
    
    def _calculate_contrast_fast(self, img_array):
        """Fast contrast calculation"""
        try:
            if len(img_array.shape) == 3:
                gray = np.mean(img_array, axis=2)
            else:
                gray = img_array
            return float(np.std(gray))
        except:
            return 0.0
    
    def _calculate_sharpness_fast(self, img_array):
        """Fast sharpness calculation"""
        try:
            if len(img_array.shape) == 3:
                gray = np.mean(img_array, axis=2)
            else:
                gray = img_array
            # Simple edge detection for speed
            grad = np.gradient(gray)
            return float(np.var(grad))
        except:
            return 0.0
    
    def _general_analysis(self, image, properties):
        """General medical image analysis"""
        analysis = {
            'description': "Image Analysis Complete",
            'recommendations': [],
            'confidence': 0.7,
            'observations': []
        }
        
        # Analyze image quality
        if properties.get('sharpness', 0) < 50:
            analysis['observations'].append("Image appears somewhat blurry")
            analysis['recommendations'].append("Try taking a clearer, sharper image")
        
        # Analyze brightness
        brightness = properties.get('mean_brightness', 128)
        if brightness < 80:
            analysis['observations'].append("Image appears underexposed")
            analysis['recommendations'].append("Ensure adequate lighting when taking the photo")
        elif brightness > 200:
            analysis['observations'].append("Image appears overexposed")
            analysis['recommendations'].append("Reduce lighting or adjust camera settings")
        
        # Color analysis
        dominant_color = properties.get('dominant_colors', {}).get('dominant', 'unknown')
        if dominant_color == 'reddish':
            analysis['observations'].append("Reddish coloration detected")
            analysis['recommendations'].append("Redness may indicate inflammation or irritation")
        
        # Create description
        if analysis['observations']:
            analysis['description'] = (
                f"General image analysis completed. Key observations: {', '.join(analysis['observations'])}. "
                "This preliminary analysis can help document visual symptoms but requires professional medical evaluation for proper diagnosis."
            )
        else:
            analysis['description'] = (
                "Image quality appears adequate for documentation. "
                "No obvious visual anomalies detected in this preliminary analysis. "
                "Professional medical evaluation is recommended for proper assessment."
            )
        
        # Add general recommendations
        analysis['recommendations'].extend([
            "Document any changes over time with additional photos",
            "Note any associated symptoms (pain, itching, etc.)",
            "Consult healthcare provider for professional evaluation",
            "Keep the affected area clean and protected"
        ])
        
        return analysis
    
    def _skin_analysis(self, image, properties):
        """Skin condition specific analysis"""
        analysis = {
            'description': "Skin Condition Assessment",
            'recommendations': [],
            'confidence': 0.6,
            'observations': []
        }
        
        # Color-based skin analysis
        dominant_color = properties.get('dominant_colors', {}).get('dominant', 'unknown')
        rgb_mean = properties.get('dominant_colors', {}).get('rgb_mean', [128, 128, 128])
        
        if dominant_color == 'reddish':
            analysis['observations'].append("Reddish discoloration present")
            analysis['recommendations'].append("Redness may indicate inflammation, irritation, or allergic reaction")
        elif dominant_color == 'bluish' or dominant_color == 'purplish':
            analysis['observations'].append("Bluish or purplish discoloration noted")
            analysis['recommendations'].append("Discoloration may require immediate medical attention")
        
        # Brightness analysis for skin
        brightness = properties.get('mean_brightness', 128)
        contrast = properties.get('contrast_level', 0)
        
        if contrast > 100:
            analysis['observations'].append("High contrast areas detected")
            analysis['recommendations'].append("Sharp contrast boundaries may indicate distinct lesions")
        
        analysis['description'] = (
            f"Skin condition preliminary assessment completed. "
            f"Observations include: {', '.join(analysis['observations']) if analysis['observations'] else 'No obvious abnormalities detected'}. "
            "This analysis is for documentation purposes only. Dermatological evaluation is essential for proper diagnosis."
        )
        
        # Add skin-specific recommendations
        analysis['recommendations'].extend([
            "Avoid scratching or irritating the area",
            "Keep area clean and dry",
            "Monitor for changes in size, color, or texture",
            "Seek dermatological consultation",
            "Document with photos taken in good lighting"
        ])
        
        return analysis
    
    def _wound_analysis(self, image, properties):
        """Wound assessment analysis"""
        analysis = {
            'description': "Wound Assessment",
            'recommendations': [],
            'confidence': 0.5,
            'observations': []
        }
        
        # Wound-specific color analysis
        dominant_color = properties.get('dominant_colors', {}).get('dominant', 'unknown')
        
        if dominant_color == 'reddish':
            analysis['observations'].append("Reddish appearance consistent with inflammation")
        elif dominant_color == 'yellowish':
            analysis['observations'].append("Yellowish coloration may indicate healing tissue or infection")
        elif dominant_color in ['bluish', 'purplish']:
            analysis['observations'].append("Unusual coloration that may require immediate attention")
        
        # Assess image clarity for wound documentation
        sharpness = properties.get('sharpness', 0)
        if sharpness > 100:
            analysis['observations'].append("Image clarity adequate for wound documentation")
        else:
            analysis['observations'].append("Image could be clearer for better assessment")
        
        analysis['description'] = (
            f"Wound assessment documentation completed. "
            f"Key observations: {', '.join(analysis['observations']) if analysis['observations'] else 'Basic wound documentation captured'}. "
            "Professional wound care evaluation is essential for proper treatment planning."
        )
        
        # Add wound-specific recommendations
        analysis['recommendations'].extend([
            "Keep wound clean and covered as directed by healthcare provider",
            "Monitor for signs of infection (increased redness, warmth, pus)",
            "Seek immediate medical attention if condition worsens",
            "Document healing progress with regular photos",
            "Follow proper wound care protocols",
            "Do not apply home remedies without medical guidance"
        ])
        
        return analysis
    
    def _rash_analysis(self, image, properties):
        """Rash evaluation analysis"""
        analysis = {
            'description': "Rash Evaluation",
            'recommendations': [],
            'confidence': 0.6,
            'observations': []
        }
        
        # Rash-specific analysis
        dominant_color = properties.get('dominant_colors', {}).get('dominant', 'unknown')
        contrast = properties.get('contrast_level', 0)
        
        if dominant_color == 'reddish':
            analysis['observations'].append("Erythematous (red) appearance noted")
        
        if contrast > 80:
            analysis['observations'].append("Well-defined borders detected")
            analysis['recommendations'].append("Distinct borders may help in identifying rash type")
        else:
            analysis['observations'].append("Diffuse or poorly defined borders")
        
        # Pattern analysis based on image properties
        brightness_std = properties.get('std_brightness', 0)
        if brightness_std > 50:
            analysis['observations'].append("Variable appearance across affected area")
        
        analysis['description'] = (
            f"Rash evaluation documentation completed. "
            f"Findings include: {', '.join(analysis['observations']) if analysis['observations'] else 'Skin irritation documented'}. "
            "Dermatological assessment is recommended for accurate diagnosis and treatment."
        )
        
        # Add rash-specific recommendations
        analysis['recommendations'].extend([
            "Avoid known allergens and irritants",
            "Keep affected area clean and dry",
            "Avoid excessive heat or friction",
            "Monitor for spreading or worsening",
            "Consider keeping a diary of potential triggers",
            "Seek medical evaluation for persistent or worsening rash"
        ])
        
        return analysis
