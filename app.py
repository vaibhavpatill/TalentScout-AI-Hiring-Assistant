import streamlit as st
import json
from datetime import datetime
import re
from config import ENDING_KEYWORDS, APP_CONFIG
from llm_service import LLMService
from data_storage import DataStorage
from styles import apply_custom_styles, create_header, create_info_card, create_question_card, create_progress_card, create_success_message
from components import create_skill_tags, create_stats_card

# Configure page
st.set_page_config(
    page_title="TalentScout - AI Hiring Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Apply custom styling
apply_custom_styles()

# Initialize session state
if 'conversation_stage' not in st.session_state:
    st.session_state.conversation_stage = 'greeting'
if 'candidate_info' not in st.session_state:
    st.session_state.candidate_info = {}
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'questions_generated' not in st.session_state:
    st.session_state.questions_generated = False
if 'current_question_index' not in st.session_state:
    st.session_state.current_question_index = 0
if 'answers' not in st.session_state:
    st.session_state.answers = {}

def generate_next_question(tech_stack, years_exp, position, question_number, previous_answers=""):
    """Generate next technical question using LLM"""
    llm = LLMService()
    return llm.generate_single_question(tech_stack, years_exp, position, question_number, previous_answers)

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def main():
    # Custom header
    create_header()
    
    # Privacy notice with custom styling
    create_info_card(
        "🔒 Privacy Notice", 
        "Your data is not stored or shared. All interactions are processed locally and deleted when you close the browser."
    )
    
    # Candidate Information Form with enhanced styling
    st.markdown("<h2 style='color: #4a5568; margin: 2rem 0 1rem 0;'>👤 Candidate Information</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        full_name = st.text_input("Full Name", key="full_name")
        email = st.text_input("Email (Optional)", key="email")
        years_exp = st.number_input("Years of Experience", min_value=0, max_value=50, value=0, key="years_exp")
    
    with col2:
        phone = st.text_input("Phone Number (Optional)", key="phone")
        location = st.text_input("Current Location", key="location")
        position = st.text_input("Desired Position", key="position")
    
    # Tech Stack Section with enhanced styling
    st.markdown("<h2 style='color: #4a5568; margin: 2rem 0 1rem 0;'>💻 Tech Stack and Role</h2>", unsafe_allow_html=True)
    tech_stack = st.text_area("Your Tech Stack (e.g., Python, Django, OpenCV)", 
                              placeholder="Enter your technologies separated by commas", key="tech_stack")
    
    # Role selection
    role = st.radio("I am a:", ["Job Seeker", "Interviewer"], key="role")
    
    # Start Interview Button
    if st.button("Start Interview", type="primary"):
        if not full_name:
            st.error("Please enter your full name to continue.")
            return
        
        if email and not validate_email(email):
            st.error("Please enter a valid email address.")
            return
        
        if not tech_stack:
            st.error("Please specify your tech stack.")
            return
        
        # Store candidate information
        st.session_state.candidate_info = {
            'full_name': full_name,
            'email': email,
            'phone': phone,
            'location': location,
            'position': position,
            'years_exp': years_exp,
            'tech_stack': tech_stack,
            'role': role,
            'timestamp': datetime.now().isoformat()
        }
        
        st.session_state.conversation_stage = 'interview'
        st.rerun()
    
    # Interview Section
    if st.session_state.conversation_stage == 'interview':
        st.markdown("<h2 style='color: #4a5568; margin: 2rem 0 1rem 0;'>🎯 Technical Interview</h2>", unsafe_allow_html=True)
        
        # Display candidate summary with enhanced styling
        with st.expander("👤 Candidate Summary", expanded=False):
            info = st.session_state.candidate_info
            
            col1, col2 = st.columns(2)
            with col1:
                create_stats_card("Experience", f"{info['years_exp']} years", "📈", "#667eea")
            with col2:
                create_stats_card("Position", info['position'] or "Not specified", "💼", "#764ba2")
            
            create_skill_tags(info['tech_stack'])
        
        # Initialize interview if not started
        if not st.session_state.questions_generated:
            st.session_state.questions_generated = True
        
        # Progress indicator
        create_progress_card(st.session_state.current_question_index + 1, 5)
        
        # Generate current question if not exists
        current_q_key = f"question_{st.session_state.current_question_index}"
        if current_q_key not in st.session_state:
            with st.spinner("🤖 Generating personalized question..."):
                previous_answers = "\n".join([f"Q{i+1}: {st.session_state.answers.get(f'answer_{i}', 'No answer')}" for i in range(st.session_state.current_question_index)])
                question = generate_next_question(
                    st.session_state.candidate_info['tech_stack'],
                    st.session_state.candidate_info['years_exp'],
                    st.session_state.candidate_info['position'],
                    st.session_state.current_question_index + 1,
                    previous_answers
                )
                st.session_state[current_q_key] = question
        
        # Display current question with custom styling
        create_question_card(
            st.session_state.current_question_index + 1,
            st.session_state[current_q_key]
        )
        
        # Enhanced answer input
        st.markdown("<h4 style='color: #4a5568; margin: 1.5rem 0 0.5rem 0;'>✍️ Your Answer</h4>", unsafe_allow_html=True)
        answer_key = f"answer_{st.session_state.current_question_index}"
        answer = st.text_area(
            "",
            value=st.session_state.answers.get(answer_key, ""),
            key=f"input_{answer_key}",
            height=120,
            placeholder="Type your answer here... You can skip if you don't know the answer."
        )
        
        # Update answer in session state (allow empty answers)
        st.session_state.answers[answer_key] = answer
        
        # Enhanced navigation with better spacing
        st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
        
        with col1:
            if st.session_state.current_question_index > 0:
                if st.button("← Previous", key="prev_btn", help="Go to previous question"):
                    st.session_state.current_question_index -= 1
                    st.rerun()
        
        with col2:
            if st.session_state.current_question_index < 4:  # Max 5 questions (0-4)
                if st.button("Next →", key="next_btn", help="Go to next question"):
                    st.session_state.current_question_index += 1
                    st.rerun()
        
        with col3:
            if st.button("Skip ⏭️", key="skip_btn", help="Skip this question"):
                if st.session_state.current_question_index < 4:
                    st.session_state.current_question_index += 1
                    st.rerun()
        
        with col4:
            if st.button("Finish 🏁", key="finish_btn", help="Complete the interview", type="primary"):
                # Save interview data
                storage = DataStorage()
                questions = {f"question_{i}": st.session_state.get(f"question_{i}", "") for i in range(5)}
                candidate_id = storage.save_interview_data(
                    st.session_state.candidate_info,
                    questions,
                    st.session_state.answers
                )
                st.session_state.candidate_id = candidate_id
                st.session_state.conversation_stage = 'ended'
                st.rerun()
        

        
        # Enhanced previous answers review
        if st.session_state.answers:
            with st.expander("📋 Review Previous Answers", expanded=False):
                for i in range(st.session_state.current_question_index):
                    q_key = f"question_{i}"
                    a_key = f"answer_{i}"
                    if q_key in st.session_state and a_key in st.session_state.answers:
                        st.markdown(f"""
                        <div style="background: #f8f9fa; padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border-left: 3px solid #667eea;">
                            <h5 style="color: #4a5568; margin-bottom: 0.5rem;">Question {i+1}</h5>
                            <p style="margin-bottom: 0.5rem; color: #2d3748;">{st.session_state[q_key]}</p>
                            <p style="margin: 0; color: #666; font-style: italic;">Answer: {st.session_state.answers[a_key] or 'No answer provided'}</p>
                        </div>
                        """, unsafe_allow_html=True)
    
    # Interview ended
    if st.session_state.conversation_stage == 'ended':
        create_success_message(f"Interview Completed! Candidate ID: {st.session_state.get('candidate_id', 'N/A')}")
        
        # Show final summary
        st.subheader("Interview Summary")
        for i in range(5):
            q_key = f"question_{i}"
            a_key = f"answer_{i}"
            if q_key in st.session_state and a_key in st.session_state.answers:
                st.write(f"**Q{i+1}:** {st.session_state[q_key]}")
                st.write(f"**A{i+1}:** {st.session_state.answers[a_key]}")
                st.write("---")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Start New Interview", key="new_interview_btn", help="Begin a fresh interview"):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()
        
        with col2:
            if st.button("📊 View All Candidates", key="view_candidates_btn", help="Review all candidate interviews"):
                st.session_state.conversation_stage = 'review'
                st.rerun()
    
    # Review candidates
    if st.session_state.conversation_stage == 'review':
        st.markdown("<h2 style='color: #4a5568; margin: 2rem 0 1rem 0;'>📊 Candidate Review</h2>", unsafe_allow_html=True)
        
        storage = DataStorage()
        candidates = storage.list_all_candidates()
        
        if candidates:
            selected_id = st.selectbox("Select Candidate ID:", candidates)
            
            if selected_id:
                data = storage.load_candidate_data(selected_id)
                if data:
                    # Enhanced candidate info display
                    st.markdown(f"<h3 style='color: #667eea; margin: 1rem 0;'>👤 {data['candidate_info']['full_name']}</h3>", unsafe_allow_html=True)
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        create_stats_card("Experience", f"{data['candidate_info']['years_exp']} years", "📈", "#667eea")
                    with col2:
                        create_stats_card("Email", "Provided" if data['candidate_info'].get('email') else "Not provided", "📧", "#764ba2")
                    with col3:
                        create_stats_card("Interview Date", data['interview_date'][:10], "📅", "#4facfe")
                    
                    create_skill_tags(data['candidate_info']['tech_stack'])
                    
                    st.markdown("<h3 style='color: #4a5568; margin: 2rem 0 1rem 0;'>📝 Questions & Answers</h3>", unsafe_allow_html=True)
                    for qa in data['questions_and_answers']:
                        if qa['question']:
                            st.markdown(f"""
                            <div class="question-card">
                                <h4 style="color: #4a5568; margin-bottom: 1rem;">Q{qa['question_number']}</h4>
                                <p style="margin-bottom: 1rem; color: #2d3748;"><strong>Question:</strong> {qa['question']}</p>
                                <p style="margin: 0; color: #4a5568;"><strong>Answer:</strong> {qa['answer'] or 'No answer provided'}</p>
                            </div>
                            """, unsafe_allow_html=True)
        else:
            create_info_card("📋 No Data", "No candidate interviews found. Complete an interview first to see data here.")
        
        if st.button("🏠 Back to Home", key="back_home_btn", help="Return to main page"):
            st.session_state.conversation_stage = 'greeting'
            st.rerun()

if __name__ == "__main__":
    main()