# 🤖 AI Brand Tagline Generator

A powerful web application that generates creative brand taglines using **Google Gemini AI**. This project features a modern glassmorphism frontend and a robust Python Flask backend powered by real generative AI.

## ✨ Features

- 🤖 **Real AI Power**: Uses Google Gemini Pro for genuine creativity
- 🏢 **Industry Intelligence**: AI understands different business contexts
- 📝 **Context-Aware**: Incorporates brand descriptions for personalized results
- 🎨 **Modern UI**: Glassmorphism design with animated gradients
- 📋 **Copy to Clipboard**: Easy copying of generated taglines
- 🚀 **Fast & Reliable**: Fallback mode when AI is unavailable
- 🔒 **Secure**: API key management with environment variables

## Project Structure

```
brand_tagline/
│
├── backend/
│   ├── app.py              # Main Flask application
│   └── requirements.txt    # Python dependencies
│
├── frontend/
│   └── index.html          # Single-page web interface
│
└── README.md              # This file
```

## Setup Instructions

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Navigate to Project Directory

Open PowerShell and navigate to the project directory:

```powershell
cd "C:\Users\Admin\Desktop\brand_tagline"
```

### Step 2: Create Virtual Environment (Recommended)

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
cd backend
pip install -r requirements.txt
```

### Step 4: Configure AI (Required for full functionality)

1. **Get Gemini API Key**: Visit https://makersuite.google.com/app/apikey
2. **Copy your API key**
3. **Edit `.env` file** in the `backend` folder:
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

**📖 Detailed AI setup guide: See `AI_SETUP_GUIDE.md`**

### Step 5: Run the Application

```powershell
python app.py
```

You should see output like:
```
Starting Brand Tagline Generator...
Backend running on: http://localhost:5000
Frontend accessible at: http://localhost:5000
```

### Step 5: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## How to Use

1. **Enter Brand Name**: Type your brand name (required)
2. **Select Industry**: Choose from available industries (optional)
3. **Add Description**: Provide a brief brand description (optional)
4. **Generate**: Click "Generate Taglines" to create 5 unique taglines
5. **Copy**: Click any tagline to copy it to your clipboard

## API Endpoints

### Generate Taglines
- **URL**: `/api/generate`
- **Method**: `POST`
- **Body**:
  ```json
  {
    "brand_name": "Your Brand",
    "industry": "tech",
    "description": "Brief description"
  }
  ```

### Health Check
- **URL**: `/api/health`
- **Method**: `GET`

## Example AI-Generated Taglines

**For a tech brand "InnovateTech":**
- "Where Innovation Meets Tomorrow"
- "Crafting Digital Destinies"
- "Beyond Code, Beyond Limits"
- "Innovation Unleashed Daily"
- "TechVision Made Reality"

**For a food brand "FreshBite":**
- "Flavors That Tell Stories"
- "Where Fresh Meets Fantastic"
- "Taste the Difference"
- "Culinary Dreams Delivered"
- "Fresh. Bold. Unforgettable."

*✨ Every generation is unique thanks to AI creativity!*

## Customization

### Adding New Industries
Edit the `industry_words` dictionary in `backend/app.py`:

```python
industry_words = {
    "your_industry": {
        "nouns": ["word1", "word2"],
        "adjectives": ["adj1", "adj2"],
        "verbs": ["verb1", "verb2"]
    }
}
```

### Adding New Templates
Add to the `TAGLINE_TEMPLATES` list in `backend/app.py`:

```python
TAGLINE_TEMPLATES.append("Your new template with {placeholders}")
```

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py`:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Module not found**: Make sure you're in the virtual environment:
   ```powershell
   venv\Scripts\Activate.ps1
   ```

3. **Permission denied**: Run PowerShell as Administrator

### Dependencies Issues

If you encounter dependency issues, try:

```powershell
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## Technologies Used

- **Backend**: Python, Flask, Flask-CORS
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **AI Logic**: Template-based generation with intelligent word selection

## Development

To modify the application:

1. **Backend changes**: Edit `backend/app.py`
2. **Frontend changes**: Edit `frontend/index.html`
3. **Restart** the Flask server to see changes

## Production Deployment

For production deployment, consider:

1. Using a WSGI server like Gunicorn
2. Setting up a reverse proxy with Nginx
3. Using environment variables for configuration
4. Adding proper logging and error handling

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork this project and submit pull requests for improvements!

---

**Happy Tagline Generating! 🚀**
