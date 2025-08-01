# Setup Instructions for LLM Integration

## 1. Get Free Groq API Key
1. Visit https://console.groq.com/
2. Sign up for a free account
3. Go to API Keys section
4. Create a new API key

## 2. Configure Environment
1. Copy `.env.example` to `.env`
2. Replace `your_groq_api_key_here` with your actual API key

## 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 4. Run Application
```bash
streamlit run app.py
```

The chatbot will now generate dynamic questions using AI instead of fixed questions!