import streamlit as st
import json
from datetime import datetime
import re
from config import ENDING_KEYWORDS, APP_CONFIG
from llm_service import LLMService
from data_storage import DataStorage

# Configure page
st.set_page_config(
    page_title="TalentScout - AI Hiring Assistant",
    page_icon="🤖",
    layout="wide"
)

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
    st.title("🤖 TalentScout - AI Hiring Assistant")
    st.markdown("*Practice or conduct technical interviews using smart AI prompts.*")
    
    # Privacy notice
    st.info("⚠️ Your data is not stored or shared. All interactions are processed locally and deleted when you close the browser.")
    
    # Candidate Information Form
    st.header("👤 Candidate Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        full_name = st.text_input("Full Name", key="full_name")
        email = st.text_input("Email (Optional)", key="email")
        years_exp = st.number_input("Years of Experience", min_value=0, max_value=50, value=0, key="years_exp")
    
    with col2:
        phone = st.text_input("Phone Number (Optional)", key="phone")
        location = st.text_input("Current Location", key="location")
        position = st.text_input("Desired Position", key="position")
    
    # Tech Stack Section
    st.header("💻 Tech Stack and Role")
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
        st.header("🎯 Technical Interview")
        
        # Display candidate summary
        with st.expander("Candidate Summary", expanded=False):
            info = st.session_state.candidate_info
            st.write(f"**Name:** {info['full_name']}")
            st.write(f"**Position:** {info['position']}")
            st.write(f"**Experience:** {info['years_exp']} years")
            st.write(f"**Tech Stack:** {info['tech_stack']}")
        
        # Initialize interview if not started
        if not st.session_state.questions_generated:
            st.session_state.questions_generated = True
        
        # Question-by-question interface
        st.subheader(f"Question {st.session_state.current_question_index + 1}")
        
        # Generate current question if not exists
        current_q_key = f"question_{st.session_state.current_question_index}"
        if current_q_key not in st.session_state:
            with st.spinner("Generating question..."):
                previous_answers = "\n".join([f"Q{i+1}: {st.session_state.answers.get(f'answer_{i}', 'No answer')}" for i in range(st.session_state.current_question_index)])
                question = generate_next_question(
                    st.session_state.candidate_info['tech_stack'],
                    st.session_state.candidate_info['years_exp'],
                    st.session_state.candidate_info['position'],
                    st.session_state.current_question_index + 1,
                    previous_answers
                )
                st.session_state[current_q_key] = question
        
        # Display current question
        st.write(f"**{st.session_state[current_q_key]}**")
        
        # Answer input for current question
        answer_key = f"answer_{st.session_state.current_question_index}"
        answer = st.text_area(
            "Your Answer:",
            value=st.session_state.answers.get(answer_key, ""),
            key=f"input_{answer_key}",
            height=100
        )
        
        # Update answer in session state (allow empty answers)
        st.session_state.answers[answer_key] = answer
        
        # Navigation buttons
        col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
        
        with col1:
            if st.session_state.current_question_index > 0:
                if st.button("← Previous"):
                    st.session_state.current_question_index -= 1
                    st.rerun()
        
        with col2:
            if st.session_state.current_question_index < 4:  # Max 5 questions (0-4)
                if st.button("Next →"):
                    st.session_state.current_question_index += 1
                    st.rerun()
        
        with col3:
            if st.button("Skip Question"):
                if st.session_state.current_question_index < 4:
                    st.session_state.current_question_index += 1
                    st.rerun()
        
        with col4:
            if st.button("Finish Interview"):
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
        
        # Show progress
        progress = (st.session_state.current_question_index + 1) / 5
        st.progress(progress, f"Question {st.session_state.current_question_index + 1} of 5")
        
        # Display previous answers
        if st.session_state.answers:
            with st.expander("Review Previous Answers", expanded=False):
                for i in range(st.session_state.current_question_index):
                    q_key = f"question_{i}"
                    a_key = f"answer_{i}"
                    if q_key in st.session_state and a_key in st.session_state.answers:
                        st.write(f"**Q{i+1}:** {st.session_state[q_key]}")
                        st.write(f"**A{i+1}:** {st.session_state.answers[a_key]}")
                        st.write("---")
    
    # Interview ended
    if st.session_state.conversation_stage == 'ended':
        st.success(f"Interview completed successfully! Candidate ID: {st.session_state.get('candidate_id', 'N/A')}")
        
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
            if st.button("Start New Interview"):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()
        
        with col2:
            if st.button("View All Candidates"):
                st.session_state.conversation_stage = 'review'
                st.rerun()
    
    # Review candidates
    if st.session_state.conversation_stage == 'review':
        st.header("📊 Candidate Review")
        
        storage = DataStorage()
        candidates = storage.list_all_candidates()
        
        if candidates:
            selected_id = st.selectbox("Select Candidate ID:", candidates)
            
            if selected_id:
                data = storage.load_candidate_data(selected_id)
                if data:
                    st.subheader(f"Candidate: {data['candidate_info']['full_name']}")
                    st.write(f"**Email:** {data['candidate_info'].get('email', 'N/A')}")
                    st.write(f"**Experience:** {data['candidate_info']['years_exp']} years")
                    st.write(f"**Tech Stack:** {data['candidate_info']['tech_stack']}")
                    st.write(f"**Interview Date:** {data['interview_date'][:10]}")
                    
                    st.subheader("Questions & Answers")
                    for qa in data['questions_and_answers']:
                        if qa['question']:
                            st.write(f"**Q{qa['question_number']}:** {qa['question']}")
                            st.write(f"**A{qa['question_number']}:** {qa['answer'] or 'No answer provided'}")
                            st.write("---")
        else:
            st.info("No candidate data found.")
        
        if st.button("Back to Home"):
            st.session_state.conversation_stage = 'greeting'
            st.rerun()

if __name__ == "__main__":
    main()