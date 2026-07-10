"""
Simple LangChain Agent for Loan Eligibility Assistant
Simplified version without complex agent framework for better compatibility
"""

import os
import json
import re
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from simple_rag import SimpleRAG as LoanPolicyRAG
from eligibility_checker import LoanEligibilityChecker
from recommendation_system import RecommendationSystem

# Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

class SimpleLoanAgent:
    def __init__(self):
        """
        Initialize the simple loan agent with all components.
        """
        self.api_key = os.environ.get("ANTHROPIC_API_KEY")
        self.base_url = "https://llmgwext-wp.tekstac.com/v1"
        
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
            temperature=0.3,
            max_tokens=2048,
            api_key=self.api_key,
            base_url=self.base_url
        )
        
        # Initialize components (RAG without vector store creation)
        self.rag_system = LoanPolicyRAG(create_vector_store=False)
        self.eligibility_checker = LoanEligibilityChecker()
        self.recommendation_system = RecommendationSystem()
        
        # Store context for conversation
        self.conversation_context = {}
    
    def _detect_intent(self, query):
        """
        Detect the intent of the user query using simple keyword matching.
        
        Returns: 'policy_qa', 'eligibility_check', or 'general'
        """
        query_lower = query.lower()
        
        # Keywords for eligibility checking
        eligibility_keywords = [
            'eligible', 'eligibility', 'qualify', 'can i get', 'can i apply',
            'approve', 'approval', 'check if', 'am i eligible', 'do i qualify'
        ]
        
        # Keywords for policy questions
        policy_keywords = [
            'policy', 'document', 'requirement', 'criteria', 'interest rate',
            'what is', 'how much', 'minimum', 'maximum', 'documents needed',
            'processing fee', 'tenure', 'guidelines'
        ]
        
        # Check for eligibility intent
        for keyword in eligibility_keywords:
            if keyword in query_lower:
                return 'eligibility_check'
        
        # Check for policy intent
        for keyword in policy_keywords:
            if keyword in query_lower:
                return 'policy_qa'
        
        # Default to policy Q&A for questions
        if '?' in query or 'what' in query_lower or 'how' in query_lower:
            return 'policy_qa'
        
        return 'general'
    
    def _extract_applicant_info(self, query):
        """
        Extract applicant information from query using regex patterns.
        
        Returns: dict with applicant information or None
        """
        applicant_info = {}
        
        # Extract salary
        salary_patterns = [
            r'salary[:\s]*₹?(\d+)',
            r'income[:\s]*₹?(\d+)',
            r'earn[:\s]*₹?(\d+)',
            r'₹(\d+)\s*(?:salary|income|per month|monthly)',
            r'(\d+)\s*(?:k|thousand)\s*(?:salary|income|per month)'
        ]
        
        for pattern in salary_patterns:
            match = re.search(pattern, query, re.IGNORECASE)
            if match:
                salary_str = match.group(1)
                if 'k' in query.lower() or 'thousand' in query.lower():
                    applicant_info['salary'] = int(salary_str) * 1000
                else:
                    applicant_info['salary'] = int(salary_str)
                break
        
        # Extract age
        age_patterns = [
            r'age[:\s]*(\d+)',
            r'(\d+)\s*years?\s*old',
            r'(\d+)\s*years?\s*age'
        ]
        
        for pattern in age_patterns:
            match = re.search(pattern, query, re.IGNORECASE)
            if match:
                applicant_info['age'] = int(match.group(1))
                break
        
        # Extract credit score
        credit_patterns = [
            r'credit[:\s]*score[:\s]*(\d+)',
            r'cibil[:\s]*(\d+)',
            r'score[:\s]*(\d{3})'
        ]
        
        for pattern in credit_patterns:
            match = re.search(pattern, query, re.IGNORECASE)
            if match:
                applicant_info['creditScore'] = int(match.group(1))
                break
        
        # Extract loan amount
        loan_patterns = [
            r'loan[:\s]*amount[:\s]*₹?(\d+)',
            r'borrow[:\s]*₹?(\d+)',
            r'₹(\d+)\s*(?:loan|lakh|lakhs)',
            r'(\d+)\s*(?:lakh|lakhs)\s*(?:loan)'
        ]
        
        for pattern in loan_patterns:
            match = re.search(pattern, query, re.IGNORECASE)
            if match:
                loan_str = match.group(1)
                if 'lakh' in query.lower():
                    applicant_info['loanAmount'] = int(loan_str) * 100000
                else:
                    applicant_info['loanAmount'] = int(loan_str)
                break
        
        # Add defaults if not present
        if 'name' not in applicant_info:
            applicant_info['name'] = 'Applicant'
        if 'loanType' not in applicant_info:
            applicant_info['loanType'] = 'personal'
        
        # Only return if we have some meaningful data
        if len(applicant_info) > 2:  # More than just name and loanType
            return applicant_info
        
        return None
    
    def query(self, user_query):
        """
        Process a user query through the simple agent.
        
        Args:
            user_query (str): The user's question or request
            
        Returns:
            str: The agent's response
        """
        try:
            # Detect intent
            intent = self._detect_intent(user_query)
            
            # Update conversation context
            applicant_info = self._extract_applicant_info(user_query)
            if applicant_info:
                self.conversation_context.update(applicant_info)
            
            # Route to appropriate component
            if intent == 'eligibility_check':
                return self._handle_eligibility_check(user_query, applicant_info)
            elif intent == 'policy_qa':
                return self._handle_policy_qa(user_query)
            else:
                return self._handle_general_query(user_query)
                
        except Exception as e:
            return f"Error processing query: {str(e)}"
    
    def _handle_eligibility_check(self, query, applicant_info):
        """Handle eligibility checking queries."""
        
        if applicant_info and len(applicant_info) >= 4:  # Have enough information
            # Perform eligibility check
            result = self.eligibility_checker.check_eligibility(applicant_info)
            
            # Format response
            response = f"**Eligibility Status:** {'ELIGIBLE' if result['eligible'] else 'NOT ELIGIBLE'}\n\n"
            response += "**Criteria Check:**\n"
            
            for rule in result['rules_passed']:
                response += f"✅ {rule}\n"
            
            for rule in result['rules_failed']:
                response += f"❌ {rule}\n"
            
            response += f"\n**Explanation:**\n{result['explanation']}"
            
            # Store for recommendations
            applicant_info['eligible'] = result['eligible']
            self.conversation_context.update(applicant_info)
            
            return response
        else:
            # Not enough information, ask for details
            return ("I'd be happy to check your eligibility! To provide an accurate assessment, "
                   "please share the following information:\n"
                   "- Your age\n"
                   "- Monthly salary\n"
                   "- Desired loan amount\n"
                   "- Credit score (if known)\n\n"
                   "Example: 'I'm 30 years old, earn ₹60,000 per month, want ₹5 lakh loan, "
                   "and my credit score is 750'")
    
    def _handle_policy_qa(self, query):
        """Handle policy-related questions."""
        try:
            answer = self.rag_system.query(query)
            return answer
        except Exception as e:
            return f"Error retrieving policy information: {str(e)}"
    
    def _handle_general_query(self, query):
        """Handle general queries with LLM."""
        
        system_message = """You are a helpful Loan Eligibility Assistant at a bank. 
Answer the user's question helpfully and professionally.
If you need specific information about the user to provide a complete answer, 
ask for it politely. If you can answer from general knowledge, do so."""
        
        messages = [
            SystemMessage(content=system_message),
            HumanMessage(content=f"User Question: {query}\n\nAnswer:")
        ]
        
        response = self.llm.invoke(messages)
        return response.content
    
    def get_recommendations(self):
        """Get recommendations based on stored context."""
        if not self.conversation_context:
            return "Please complete an eligibility check first to get personalized recommendations."
        
        recommendations = self.recommendation_system.get_recommendations(self.conversation_context)
        return recommendations
    
    def clear_context(self):
        """Clear conversation context."""
        self.conversation_context = {}
        return "Conversation context cleared."


# Test the simple loan agent
if __name__ == "__main__":
    print("Initializing Simple Loan Agent...")
    agent = SimpleLoanAgent()
    
    print("\n" + "="*70)
    print("Testing Simple Loan Agent")
    print("="*70 + "\n")
    
    test_queries = [
        "What is the minimum salary required for a personal loan?",
        "I'm 30 years old, earn ₹60,000 per month, want ₹5 lakh loan, and my credit score is 750. Am I eligible?",
        "What documents are required for a home loan?"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"Query {i}: {query}")
        print("-" * 70)
        response = agent.query(query)
        print(response)
        print("\n" + "="*70 + "\n")