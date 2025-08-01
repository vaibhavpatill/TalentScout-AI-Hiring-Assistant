import json
import os
import uuid
from datetime import datetime

class DataStorage:
    def __init__(self, data_dir="interview_data"):
        self.data_dir = data_dir
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
    
    def generate_candidate_id(self):
        """Generate unique candidate ID"""
        return str(uuid.uuid4())[:8]
    
    def save_interview_data(self, candidate_info, questions, answers):
        """Save complete interview data"""
        candidate_id = self.generate_candidate_id()
        
        interview_data = {
            "candidate_id": candidate_id,
            "candidate_info": candidate_info,
            "interview_date": datetime.now().isoformat(),
            "questions_and_answers": [
                {
                    "question_number": i + 1,
                    "question": questions.get(f"question_{i}", ""),
                    "answer": answers.get(f"answer_{i}", "")
                }
                for i in range(5)
            ]
        }
        
        filename = f"{self.data_dir}/candidate_{candidate_id}.json"
        with open(filename, 'w') as f:
            json.dump(interview_data, f, indent=2)
        
        return candidate_id
    
    def load_candidate_data(self, candidate_id):
        """Load candidate interview data"""
        filename = f"{self.data_dir}/candidate_{candidate_id}.json"
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
        return None
    
    def list_all_candidates(self):
        """List all candidate IDs"""
        candidates = []
        for filename in os.listdir(self.data_dir):
            if filename.startswith("candidate_") and filename.endswith(".json"):
                candidate_id = filename.replace("candidate_", "").replace(".json", "")
                candidates.append(candidate_id)
        return candidates