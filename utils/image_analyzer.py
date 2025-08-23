from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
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
    
    def _preprocess_image(self, image):
        """Preprocess image for analysis"""
        try:
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize if too large (maintain aspect ratio)
            max_size = 1024
            if max(image.size) > max_size:
                ratio = max_size / max(image.size)
                new_size = tuple(int(dim * ratio) for dim in image.size)
                image = image.resize(new_size, Image.Resampling.LANCZOS)
            
            # Enhance image quality
            enhancer = ImageEnhance.Sharpness(image)
            image = enhancer.enhance(1.2)
            
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(1.1)
            
            return image
            
        except Exception as e:
            st.error(f"Image preprocessing error: {str(e)}")
            return image
    
    def _get_image_properties(self, image):
        """Extract basic properties from image"""
        try:
            # Convert to numpy array for analysis
            img_array = np.array(image)
            
            properties = {
                'width': image.size[0],
                'height': image.size[1],
                'channels': len(img_array.shape),
                'mean_brightness': np.mean(img_array),
                'std_brightness': np.std(img_array),
                'dominant_colors': self._get_dominant_colors(img_array),
                'contrast_level': self._calculate_contrast(img_array),
                'sharpness': self._calculate_sharpness(img_array)
            }
            
            return properties
            
        except Exception as e:
            st.error(f"Image property extraction error: {str(e)}")
            return {}
    
    def _get_dominant_colors(self, img_array):
        """Get dominant colors in the image"""
        try:
            # Flatten the image and get unique colors
            pixels = img_array.reshape(-1, img_array.shape[-1])
            
            # Calculate mean color values
            mean_color = np.mean(pixels, axis=0)
            
            # Determine dominant color characteristics
            r, g, b = mean_color
            
            if r > g and r > b:
                dominant = "reddish"
            elif g > r and g > b:
                dominant = "greenish"
            elif b > r and b > g:
                dominant = "bluish"
            elif r + g > b:
                dominant = "yellowish"
            elif r + b > g:
                dominant = "purplish"
            else:
                dominant = "neutral"
            
            return {
                'dominant': dominant,
                'rgb_mean': [int(r), int(g), int(b)]
            }
        except:
            return {'dominant': 'unknown', 'rgb_mean': [128, 128, 128]}
    
    def _calculate_contrast(self, img_array):
        """Calculate image contrast"""
        try:
            gray = np.mean(img_array, axis=2) if len(img_array.shape) == 3 else img_array
            return np.std(gray)
        except:
            return 0
    
    def _calculate_sharpness(self, img_array):
        """Calculate image sharpness"""
        try:
            gray = np.mean(img_array, axis=2) if len(img_array.shape) == 3 else img_array
            # Use Laplacian variance as sharpness measure
            laplacian_var = np.var(np.gradient(gray))
            return laplacian_var
        except:
            return 0
    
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
