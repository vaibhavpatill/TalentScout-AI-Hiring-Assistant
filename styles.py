import streamlit as st

def apply_custom_styles():
    """Apply custom CSS styling to the Streamlit app"""
    st.markdown("""
    <style>
    /* Main app styling */
    .main {
        padding-top: 2rem;
    }
    
    /* Custom header styling */
    .custom-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .custom-header h1 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .custom-header p {
        color: rgba(255, 255, 255, 0.9);
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
    }
    
    /* Card styling */
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    /* Question card styling */
    .question-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        border: 1px solid #e1e8ed;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    }
    
    /* Progress styling */
    .progress-container {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    /* Success message styling */
    .success-message {
        background: linear-gradient(90deg, #56ab2f 0%, #a8e6cf 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 1rem 0;
    }
    
    /* Warning styling */
    .warning-box {
        background: linear-gradient(90deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.6s ease-out;
    }
    </style>
    """, unsafe_allow_html=True)

def create_header():
    """Create custom header with gradient background"""
    st.markdown("""
    <div class="custom-header fade-in">
        <h1>🤖 TalentScout</h1>
        <p>AI-Powered Hiring Assistant</p>
    </div>
    """, unsafe_allow_html=True)

def create_info_card(title, content):
    """Create styled information card"""
    st.markdown(f"""
    <div class="info-card fade-in">
        <h3 style="color: #667eea; margin-bottom: 1rem;">{title}</h3>
        <p style="margin: 0; color: #666;">{content}</p>
    </div>
    """, unsafe_allow_html=True)

def create_question_card(question_num, question_text):
    """Create styled question card"""
    st.markdown(f"""
    <div class="question-card fade-in">
        <h3 style="color: #4a5568; margin-bottom: 1rem;">Question {question_num}</h3>
        <p style="font-size: 1.1rem; line-height: 1.6; margin: 0; color: #2d3748;">{question_text}</p>
    </div>
    """, unsafe_allow_html=True)

def create_progress_card(current, total):
    """Create styled progress indicator"""
    progress_percent = (current / total) * 100
    st.markdown(f"""
    <div class="progress-container fade-in">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
            <span style="font-weight: 600; color: #4a5568;">Interview Progress</span>
            <span style="color: #667eea; font-weight: 600;">{current}/{total}</span>
        </div>
        <div style="background: #e2e8f0; border-radius: 10px; height: 8px; overflow: hidden;">
            <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); height: 100%; width: {progress_percent}%; transition: width 0.3s ease;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def create_success_message(message):
    """Create styled success message"""
    st.markdown(f"""
    <div class="success-message fade-in">
        <h3 style="margin: 0; color: white;">✅ {message}</h3>
    </div>
    """, unsafe_allow_html=True)