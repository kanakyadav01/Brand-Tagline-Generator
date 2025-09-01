from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend', static_url_path='/static')
CORS(app)

# Configure Gemini AI
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

if not GEMINI_API_KEY or GEMINI_API_KEY == 'your_gemini_api_key_here':
    print("⚠️  WARNING: Please set your GEMINI_API_KEY in the .env file")
    print("🔑 Get your API key from: https://makersuite.google.com/app/apikey")
    USE_AI = False
else:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    USE_AI = True
    print("✅ Gemini AI initialized successfully!")

def validate_tagline_length(taglines):
    """
    Validate and filter taglines to ensure they are 8-10 words
    """
    valid_taglines = []
    for tagline in taglines:
        word_count = len(tagline.strip().split())
        if 8 <= word_count <= 10:
            valid_taglines.append(tagline)
        else:
            # Try to adjust if close to range
            words = tagline.strip().split()
            if word_count > 10:
                # Truncate to 10 words
                adjusted = ' '.join(words[:10])
                valid_taglines.append(adjusted)
            elif word_count < 8:
                # Skip if too short, will be replaced by fallback
                continue
    
    return valid_taglines

def generate_taglines_with_ai(brand_name, industry="", description=""):
    """
    Generate taglines using Google Gemini AI
    """
    try:
        # Create a detailed prompt for the AI
        prompt = f"""
You are a creative marketing expert and brand strategist. Generate 5 unique, creative, and memorable taglines for a brand.

Brand Details:
- Brand Name: {brand_name}
- Industry: {industry if industry else "General"}
- Description: {description if description else "Not provided"}

Requirements for taglines:
1. Each tagline must be EXACTLY 8-10 words long
2. Count words carefully - this is crucial
3. Make them catchy, memorable, and unique
4. Make them suitable for the {industry if industry else "general"} industry
5. Avoid clichés and generic phrases
6. Focus on brand personality and value proposition
7. Make them sound modern and professional
8. Ensure each tagline flows naturally and sounds complete

Return exactly 5 taglines as a JSON array in this format:
["tagline1", "tagline2", "tagline3", "tagline4", "tagline5"]

Example output format (each 8-10 words):
["Transforming Ideas Into Digital Solutions That Drive Success", "Where Innovation Meets Excellence In Every Single Project", "Building Tomorrow's Technology With Today's Creative Vision Forward", "Your Partner In Creating Exceptional Digital Experiences Together", "Crafting Intelligent Solutions That Empower Businesses To Thrive"]
"""

        response = model.generate_content(prompt)
        
        # Try to parse JSON response
        try:
            # Clean the response text
            response_text = response.text.strip()
            
            # Try to extract JSON array from response
            if response_text.startswith('[') and response_text.endswith(']'):
                taglines = json.loads(response_text)
            else:
                # If not proper JSON, try to extract taglines manually
                lines = response_text.split('\n')
                taglines = []
                for line in lines:
                    line = line.strip()
                    if line and not line.startswith('#') and not line.startswith('*'):
                        # Remove quotes and clean up
                        clean_line = line.strip('"').strip("'").strip('- ').strip()
                        if clean_line and len(clean_line) < 100:  # Reasonable tagline length
                            taglines.append(clean_line)
                
                # Take first 5 taglines
                taglines = taglines[:5]
            
            # Validate tagline word count
            validated_taglines = validate_tagline_length(taglines)
            
            # Ensure we have 5 taglines
            if len(validated_taglines) < 5:
                # Add fallback taglines for missing ones
                fallback = generate_fallback_taglines(brand_name, industry)
                validated_taglines.extend(fallback[:5-len(validated_taglines)])
            
            return validated_taglines[:5]
            
        except json.JSONDecodeError:
            # Fallback parsing
            response_lines = response.text.split('\n')
            taglines = []
            for line in response_lines:
                line = line.strip().strip('"').strip("'").strip('- ').strip()
                if line and len(line) > 20:  # Minimum reasonable length for 8+ words
                    taglines.append(line)
            
            # Validate and return
            validated_taglines = validate_tagline_length(taglines)
            if validated_taglines:
                return validated_taglines[:5]
            else:
                return generate_fallback_taglines(brand_name, industry)
            
    except Exception as e:
        print(f"AI Generation Error: {str(e)}")
        return generate_fallback_taglines(brand_name, industry)

def generate_fallback_taglines(brand_name, industry=""):
    """
    Fallback tagline generation when AI is unavailable
    """
    industry_templates = {
        "tech": [
            f"{brand_name} - Pioneering Innovation That Transforms Digital Experiences Today",
            "Where Advanced Technology Meets Creative Vision For Tomorrow's Solutions",
            "Coding Revolutionary Software That Powers The Future Of Business",
            "Building Digital Dreams Into Real World Success Stories Daily",
            "Engineering Intelligent Solutions That Drive Innovation Across Every Industry"
        ],
        "food": [
            f"{brand_name} - Crafting Exceptional Flavors That Delight Every Single Taste",
            "Where Premium Quality Ingredients Meet Traditional Cooking Excellence Always",
            "Creating Culinary Experiences That Bring Families Together In Joy",
            "Fresh Ingredients Transformed Into Memorable Dining Experiences Every Time",
            "Serving Authentic Flavors That Tell Stories Of Culinary Heritage"
        ],
        "health": [
            f"{brand_name} - Dedicated To Your Complete Wellness Journey Every Day",
            "Where Compassionate Care Meets Advanced Medical Excellence For You",
            "Healing Lives Through Innovative Healthcare Solutions That Actually Work",
            "Your Trusted Partner In Building A Healthier Tomorrow Together",
            "Caring Beyond Medicine To Transform Lives With Genuine Compassion"
        ],
        "finance": [
            f"{brand_name} - Building Wealth Through Smart Financial Planning Strategies",
            "Where Your Financial Dreams Meet Expert Guidance For Success",
            "Securing Your Future Through Intelligent Investment Solutions That Work",
            "Growing Your Wealth With Trusted Financial Expertise And Care",
            "Managing Money Wisely To Create Lasting Financial Security Together"
        ],
        "fashion": [
            f"{brand_name} - Defining Style That Expresses Your Unique Personality Perfectly",
            "Where Timeless Elegance Meets Modern Fashion For Every Occasion",
            "Creating Fashion Statements That Reflect Your Individual Style Journey",
            "Designing Clothes That Make You Feel Confident And Beautiful",
            "Your Style Story Begins Here With Our Fashion Expertise"
        ]
    }
    
    if industry in industry_templates:
        return industry_templates[industry]
    else:
        return [
            f"{brand_name} - Delivering Excellence Through Innovation That Transforms Your Experience",
            "Where Premium Quality Meets Exceptional Service For Outstanding Results",
            "Your Vision Becomes Reality Through Our Dedicated Expert Team",
            "Creating Solutions That Go Beyond Your Highest Expectations Always",
            "Crafting Tomorrow's Success Stories With Today's Innovative Thinking Approach"
        ]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_taglines():
    try:
        data = request.get_json()
        
        if not data or 'brand_name' not in data:
            return jsonify({'error': 'Brand name is required'}), 400
        
        brand_name = data['brand_name'].strip()
        industry = data.get('industry', '').strip()
        description = data.get('description', '').strip()
        
        if not brand_name:
            return jsonify({'error': 'Brand name cannot be empty'}), 400
        
        # Generate taglines using AI or fallback
        if USE_AI:
            taglines = generate_taglines_with_ai(brand_name, industry, description)
        else:
            taglines = generate_fallback_taglines(brand_name, industry)
            print("⚠️  Using fallback taglines. Set GEMINI_API_KEY for AI generation.")
        
        return jsonify({
            'success': True,
            'taglines': taglines,
            'brand_name': brand_name.title(),
            'ai_powered': USE_AI
        })
    
    except Exception as e:
        print(f"Error generating taglines: {str(e)}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy', 
        'message': 'AI Brand Tagline Generator API is running',
        'ai_enabled': USE_AI,
        'model': 'Google Gemini Pro' if USE_AI else 'Fallback Templates'
    })

if __name__ == '__main__':
    print("🚀 Starting AI Brand Tagline Generator...")
    print(f"🤖 AI Mode: {'Enabled (Gemini Pro)' if USE_AI else 'Disabled (Fallback)'}")
    if not USE_AI:
        print("💡 To enable AI: Add your Gemini API key to .env file")
        print("🔗 Get API key: https://makersuite.google.com/app/apikey")
    print("🌐 Backend running on: http://localhost:5000")
    print("🎨 Frontend accessible at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
