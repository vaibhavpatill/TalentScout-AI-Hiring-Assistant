# TalentScout - AI Hiring Assistant

An intelligent chatbot for initial candidate screening and technical interviews, built with Streamlit.

## Project Overview

TalentScout is a recruitment chatbot that assists in the initial screening of technology candidates by:
- Collecting essential candidate information
- Generating relevant technical questions based on declared tech stack
- Maintaining coherent conversation flow
- Providing a seamless interview experience

## Features

- **Information Gathering**: Collects name, contact details, experience, and tech stack
- **Dynamic Question Generation**: Creates 3-5 technical questions based on candidate's technologies
- **Context-Aware Chat**: Maintains conversation flow with proper context handling
- **Privacy Focused**: All data processed locally, no external storage
- **Clean UI**: Intuitive Streamlit interface for easy interaction

## Installation Instructions

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup Steps

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd project_aiml
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Access the application**
   - Open your browser and navigate to `http://localhost:8501`

## Usage Guide

### For Job Seekers
1. Fill in your personal information (name is required)
2. Specify your tech stack (e.g., "Python, Django, React, SQL")
3. Select "Job Seeker" role
4. Click "Start Interview"
5. Answer the generated technical questions
6. Type "bye" or click "End Interview" to finish

### For Interviewers
1. Fill in candidate information
2. Select "Interviewer" role
3. Use the generated questions to conduct interviews
4. Review candidate responses in real-time

## Technical Details

### Architecture
- **Frontend**: Streamlit for web interface
- **Backend**: Python with session state management
- **Data Storage**: Local session storage (no persistence)

### Libraries Used
- `streamlit`: Web application framework
- `json`: Data serialization
- `datetime`: Timestamp handling
- `re`: Email validation

### Supported Technologies
The system generates questions for:
- Python, JavaScript, Java
- React, Django
- SQL databases
- And more (easily extensible)

## Prompt Design

### Information Gathering Strategy
- **Progressive Disclosure**: Collect information in logical steps
- **Validation**: Real-time email format validation
- **Optional Fields**: Flexible data collection without forcing all fields

### Technical Question Generation
- **Tech Stack Parsing**: Extracts technologies from comma-separated input
- **Question Mapping**: Pre-defined question bank for each technology
- **Adaptive Selection**: Selects 2 questions per technology, max 5 total
- **Relevance Focus**: Questions tailored to declared skill level

### Context Management
- **Session State**: Maintains conversation context across interactions
- **Chat History**: Preserves full conversation flow
- **Stage Tracking**: Manages interview progression states

## Challenges & Solutions

### Challenge 1: Context Preservation
**Problem**: Maintaining conversation context across Streamlit reruns
**Solution**: Used `st.session_state` to persist data and conversation history

### Challenge 2: Dynamic Question Generation
**Problem**: Creating relevant questions for diverse tech stacks
**Solution**: Implemented a mapping system with predefined question banks

### Challenge 3: User Experience Flow
**Problem**: Seamless transition between information gathering and interview
**Solution**: Stage-based conversation management with clear UI transitions

### Challenge 4: Data Privacy
**Problem**: Handling sensitive candidate information securely
**Solution**: Local-only processing with session-based storage and clear privacy notices

## Data Handling

### Privacy Compliance
- **Local Processing**: All data handled in browser session
- **No Persistence**: Data deleted when browser closes
- **GDPR Compliant**: Clear privacy notices and minimal data collection
- **Optional Fields**: Reduces mandatory personal information

### Data Structure
```python
candidate_info = {
    'full_name': str,
    'email': str (optional),
    'phone': str (optional),
    'location': str,
    'position': str,
    'years_exp': int,
    'tech_stack': str,
    'role': str,
    'timestamp': str
}
```

## Code Quality

### Structure
- **Modular Functions**: Separate functions for validation, question generation
- **Clean Separation**: UI logic separated from business logic
- **Error Handling**: Input validation and user feedback

### Best Practices
- **Type Hints**: Clear function signatures
- **Documentation**: Comprehensive docstrings
- **Minimal Dependencies**: Only essential libraries used
- **Responsive Design**: Works on different screen sizes

## Future Enhancements

### Potential Improvements
- **LLM Integration**: Connect to GPT/Claude for dynamic responses
- **Sentiment Analysis**: Gauge candidate emotions during interview
- **Multi-language Support**: Support for different languages
- **Advanced Analytics**: Interview performance metrics
- **Cloud Deployment**: AWS/GCP hosting with database persistence

### Scalability Considerations
- **Database Integration**: For persistent candidate storage
- **API Architecture**: RESTful endpoints for mobile apps
- **Load Balancing**: Handle multiple concurrent interviews
- **Caching**: Improve question generation performance

## Demo

To see the application in action:
1. Run `streamlit run app.py`
2. Fill in sample candidate information
3. Enter tech stack like "Python, React, SQL"
4. Start the interview and interact with generated questions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Please ensure compliance with local data privacy regulations when deploying.