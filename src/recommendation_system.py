"""
Personalized Recommendation System for Loan Applicants
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

class RecommendationSystem:
    def __init__(self):
        """
        Initialize the recommendation system.
        """
        self.api_key = os.environ.get("ANTHROPIC_API_KEY")
        self.base_url = "https://llmgwext-wp.tekstac.com/v1"
        
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
            temperature=0.5,
            max_tokens=1024,
            api_key=self.api_key,
            base_url=self.base_url
        )
    
    def get_recommendations(self, applicant_data):
        """
        Generate personalized recommendations for an applicant.
        
        Args:
            applicant_data (dict): Dictionary containing applicant information
                - name: str
                - age: int
                - salary: float (monthly salary)
                - loanAmount: float
                - creditScore: int
                - loanType: str (optional)
                - eligible: bool (result from eligibility check)
        
        Returns:
            str: Personalized recommendations
        """
        name = applicant_data.get('name', 'Applicant')
        age = applicant_data.get('age', 0)
        salary = applicant_data.get('salary', 0)
        loan_amount = applicant_data.get('loanAmount', 0)
        credit_score = applicant_data.get('creditScore', 0)
        loan_type = applicant_data.get('loanType', 'personal')
        is_eligible = applicant_data.get('eligible', False)
        
        # Analyze the applicant's profile
        analysis = self._analyze_profile(age, salary, credit_score, loan_amount, is_eligible)
        
        # Generate recommendations using LLM
        recommendations = self._generate_recommendations(
            name, age, salary, loan_amount, credit_score, 
            loan_type, is_eligible, analysis
        )
        
        return recommendations
    
    def _analyze_profile(self, age, salary, credit_score, loan_amount, is_eligible):
        """
        Analyze the applicant's financial profile.
        """
        analysis = {
            'age_status': 'good' if age >= 25 else 'young',
            'income_status': 'high' if salary >= 75000 else 'medium' if salary >= 50000 else 'low',
            'credit_status': 'excellent' if credit_score >= 750 else 'good' if credit_score >= 700 else 'fair' if credit_score >= 650 else 'poor',
            'loan_burden': (loan_amount / (salary * 12)) if salary > 0 else float('inf'),
            'eligible': is_eligible
        }
        return analysis
    
    def _generate_recommendations(self, name, age, salary, loan_amount, credit_score, 
                                 loan_type, is_eligible, analysis):
        """
        Generate personalized recommendations using LLM.
        """
        eligibility_status = "ELIGIBLE FOR LOAN" if is_eligible else "NOT ELIGIBLE FOR LOAN"
        
        system_message = """You are a financial advisor at a bank. Provide personalized recommendations for a loan applicant.

Provide recommendations in the following format:

**ELIGIBILITY STATUS:** [Clear statement]

**RECOMMENDATIONS:**
1. [Specific actionable recommendation]
2. [Specific actionable recommendation]
3. [Specific actionable recommendation]

**NEXT STEPS:**
- [Step 1]
- [Step 2]
- [Step 3]

**ADDITIONAL TIPS:**
- [Helpful financial tip]
- [Another helpful tip]

Guidelines:
- If eligible: Focus on next steps, documentation, and tips for getting better rates
- If not eligible: Focus on improving credit score, increasing income, and when to reapply
- Be specific and actionable
- Provide realistic timelines
- Maintain a helpful and encouraging tone
- Include at least 3 recommendations and 3 next steps"""
        
        user_message = f"""Applicant Details:
- Name: {name}
- Age: {age}
- Monthly Salary: ₹{salary:,}
- Loan Amount: ₹{loan_amount:,}
- Credit Score: {credit_score}
- Loan Type: {loan_type}
- Eligibility Status: {eligibility_status}

Profile Analysis:
- Age Category: {analysis['age_status']}
- Income Level: {analysis['income_status']}
- Credit Standing: {analysis['credit_status']}
- Loan Burden: {analysis['loan_burden']:.1f}x annual income

Please provide personalized recommendations:"""
        
        messages = [
            SystemMessage(content=system_message),
            HumanMessage(content=user_message)
        ]
        
        response = self.llm.invoke(messages)
        return response.content


# Test the recommendation system
if __name__ == "__main__":
    print("Testing Recommendation System")
    print("="*50 + "\n")
    
    recommender = RecommendationSystem()
    
    # Test case 1: Eligible applicant
    print("Test Case 1: Eligible Applicant")
    print("-" * 50)
    applicant1 = {
        "name": "John",
        "age": 30,
        "salary": 60000,
        "loanAmount": 500000,
        "creditScore": 750,
        "loanType": "personal",
        "eligible": True
    }
    
    recommendations1 = recommender.get_recommendations(applicant1)
    print(recommendations1)
    print("\n" + "="*50 + "\n")
    
    # Test case 2: Ineligible applicant
    print("Test Case 2: Ineligible Applicant")
    print("-" * 50)
    applicant2 = {
        "name": "Jane",
        "age": 20,
        "salary": 25000,
        "loanAmount": 300000,
        "creditScore": 650,
        "loanType": "personal",
        "eligible": False
    }
    
    recommendations2 = recommender.get_recommendations(applicant2)
    print(recommendations2)
    print("\n" + "="*50 + "\n")
    
    # Test case 3: Borderline applicant
    print("Test Case 3: Borderline Applicant")
    print("-" * 50)
    applicant3 = {
        "name": "Mike",
        "age": 24,
        "salary": 45000,
        "loanAmount": 400000,
        "creditScore": 695,
        "loanType": "personal",
        "eligible": False
    }
    
    recommendations3 = recommender.get_recommendations(applicant3)
    print(recommendations3)