# hr_agent.py
import os
from dotenv import load_dotenv
from policies import POLICIES

load_dotenv()

class HRAgent:
    def __init__(self):
        # Initialize without LLM for now (we'll add it after fixing dependencies)
        self.api_key = os.getenv("OPENAI_API_KEY")
        
    def search_policies(self, user_query):
        """Search through policies for relevant ones"""
        user_query_lower = user_query.lower()
        relevant_policies = []
        
        for key, policy in POLICIES.items():
            if (key in user_query_lower or 
                policy["title"].lower() in user_query_lower or
                any(word in policy["content"].lower() for word in user_query_lower.split())):
                relevant_policies.append(policy)
        
        return relevant_policies
    
    def generate_response(self, user_query):
        """Generate response based on policies"""
        relevant_policies = self.search_policies(user_query)
        
        if not relevant_policies:
            return "I'm not sure about that. Try asking about: Leave, Health Insurance, Remote Work, Performance Bonus, or Professional Development."
        
        # Build response from policies
        policies_text = "\n".join([
            f"**{p['title']}:** {p['content']}"
            for p in relevant_policies
        ])
        
        response = f"Based on our company policies:\n\n{policies_text}"
        return response