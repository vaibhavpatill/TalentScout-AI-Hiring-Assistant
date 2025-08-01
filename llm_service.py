import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    def generate_single_question(self, tech_stack, years_exp, position, question_number, previous_answers=""):
        """Generate a single technical question using LLM"""
        context = f"Previous answers: {previous_answers}" if previous_answers else ""
        prompt = f"""Generate 1 technical interview question #{question_number} for a candidate with:
- Tech Stack: {tech_stack}
- Experience: {years_exp} years
- Position: {position}
{context}

Requirements:
- Question should be appropriate for {years_exp} years of experience
- Focus on practical knowledge and problem-solving
- Return only the question without numbering
- Make it different from previous questions"""

        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama3-8b-8192",
                temperature=0.7,
                max_tokens=200
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating question: {str(e)}"
    
    def get_response(self, user_input, context):
        """Generate contextual response to user input"""
        prompt = f"""You are TalentScout, an AI interviewer. 
Context: {context}
User said: {user_input}

Provide a brief, encouraging response that:
- Acknowledges their answer
- Asks a relevant follow-up if appropriate
- Maintains professional interview tone
- Keep response under 50 words"""

        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama3-8b-8192",
                temperature=0.5,
                max_tokens=150
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return "Thank you for your response. Please continue with the next question."