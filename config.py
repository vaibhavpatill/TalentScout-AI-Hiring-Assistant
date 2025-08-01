# Configuration file for TalentScout AI Hiring Assistant

# Technical questions database
TECH_QUESTIONS = {
    'python': [
        "Explain the difference between list and tuple in Python.",
        "What is a decorator in Python and how would you use it?",
        "How does Python's GIL (Global Interpreter Lock) work?",
        "What are Python generators and when would you use them?",
        "Explain the concept of duck typing in Python."
    ],
    'javascript': [
        "What is the difference between let, const, and var?",
        "Explain event bubbling and event capturing.",
        "What are closures in JavaScript?",
        "How does prototypal inheritance work in JavaScript?",
        "What is the event loop in JavaScript?"
    ],
    'react': [
        "What is the difference between state and props?",
        "Explain the React component lifecycle.",
        "What are React hooks and why are they useful?",
        "How does virtual DOM work in React?",
        "What is the purpose of keys in React lists?"
    ],
    'django': [
        "Explain Django's MVT architecture.",
        "What is Django ORM and how does it work?",
        "How do you handle database migrations in Django?",
        "What are Django middlewares and how do they work?",
        "Explain Django's authentication system."
    ],
    'sql': [
        "What is the difference between INNER JOIN and LEFT JOIN?",
        "Explain database normalization.",
        "How would you optimize a slow SQL query?",
        "What are database indexes and when should you use them?",
        "Explain ACID properties in databases."
    ],
    'java': [
        "Explain the concept of inheritance in Java.",
        "What is the difference between abstract class and interface?",
        "How does garbage collection work in Java?",
        "What are Java generics and why are they useful?",
        "Explain the difference between checked and unchecked exceptions."
    ],
    'node.js': [
        "What is the event loop in Node.js?",
        "How do you handle asynchronous operations in Node.js?",
        "What is the difference between require() and import?",
        "Explain middleware in Express.js.",
        "How do you handle errors in Node.js applications?"
    ],
    'mongodb': [
        "What is the difference between SQL and NoSQL databases?",
        "Explain MongoDB's document structure.",
        "What are MongoDB aggregation pipelines?",
        "How do you handle relationships in MongoDB?",
        "What is sharding in MongoDB?"
    ]
}

# Conversation ending keywords
ENDING_KEYWORDS = [
    'bye', 'goodbye', 'thank you', 'thanks', 'end', 
    'finish', 'done', 'exit', 'quit', 'stop'
]

# Application settings
APP_CONFIG = {
    'max_questions': 5,
    'questions_per_tech': 2,
    'session_timeout': 3600,  # 1 hour in seconds
    'max_chat_history': 100
}