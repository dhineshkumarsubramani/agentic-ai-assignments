"""
Loan Eligibility Checker with Business Rules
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

class LoanEligibilityChecker:
    def __init__(self):
        """
        Initialize the loan eligibility checker.
        """
        self.api_key = os.environ.get("ANTHROPIC_API_KEY")
        self.base_url = "https://llmgwext-wp.tekstac.com/v1"
        
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
            temperature=0.3,
            max_tokens=1024,
            api_key=self.api_key,
            base_url=self.base_url
        )
    
    def check_eligibility(self, applicant_data):
        """
        Check loan eligibility based on business rules.
        
        Args:
            applicant_data (dict): Dictionary containing applicant information
                - name: str
                - age: int
                - salary: float (monthly salary)
                - loanAmount: float
                - creditScore: int
                - loanType: str (optional, 'personal' or 'home')
        
        Returns:
            dict: Eligibility result with status and reasons
        """
        # Extract applicant information
        name = applicant_data.get('name', 'Applicant')
        age = applicant_data.get('age', 0)
        salary = applicant_data.get('salary', 0)
        loan_amount = applicant_data.get('loanAmount', 0)
        credit_score = applicant_data.get('creditScore', 0)
        loan_type = applicant_data.get('loanType', 'personal').lower()
        
        # Business rules
        rules_passed = []
        rules_failed = []
        
        # Age check
        if age >= 21:
            rules_passed.append(f"Age criteria satisfied ({age} >= 21)")
        else:
            rules_failed.append(f"Age criteria not met ({age} < 21)")
        
        # Salary check (different for personal vs home loan)
        min_salary = 40000 if loan_type == 'home' else 30000
        if salary >= min_salary:
            rules_passed.append(f"Salary criteria satisfied (₹{salary:,} >= ₹{min_salary:,})")
        else:
            rules_failed.append(f"Salary criteria not met (₹{salary:,} < ₹{min_salary:,})")
        
        # Credit score check
        if credit_score >= 700:
            rules_passed.append(f"Credit score acceptable ({credit_score} >= 700)")
        else:
            rules_failed.append(f"Credit score too low ({credit_score} < 700)")
        
        # Loan amount check (maximum 10x monthly salary)
        max_loan_amount = salary * 10
        if loan_amount <= max_loan_amount:
            rules_passed.append(f"Loan amount within limit (₹{loan_amount:,} <= ₹{max_loan_amount:,})")
        else:
            rules_failed.append(f"Loan amount exceeds limit (₹{loan_amount:,} > ₹{max_loan_amount:,})")
        
        # Determine eligibility
        is_eligible = len(rules_failed) == 0
        
        # Generate explanation using LLM
        explanation = self._generate_explanation(
            name, age, salary, loan_amount, credit_score, 
            loan_type, rules_passed, rules_failed, is_eligible
        )
        
        return {
            'eligible': is_eligible,
            'rules_passed': rules_passed,
            'rules_failed': rules_failed,
            'explanation': explanation
        }
    
    def _generate_explanation(self, name, age, salary, loan_amount, credit_score, 
                             loan_type, rules_passed, rules_failed, is_eligible):
        """
        Generate a detailed explanation using LLM.
        """
        rules_passed_str = "\n".join([f"- {rule}" for rule in rules_passed]) if rules_passed else "None"
        rules_failed_str = "\n".join([f"- {rule}" for rule in rules_failed]) if rules_failed else "None"
        decision = "APPROVED" if is_eligible else "REJECTED"
        
        system_message = """You are a loan officer at a bank. Provide a clear and professional explanation for a loan decision.
Please provide:
1. A clear statement of whether the loan is approved or rejected
2. Brief explanation of the key factors that influenced the decision
3. If rejected, provide constructive feedback on what can be improved
4. Keep the tone professional and empathetic"""
        
        user_message = f"""Applicant Details:
- Name: {name}
- Age: {age}
- Monthly Salary: ₹{salary:,}
- Loan Amount: ₹{loan_amount:,}
- Credit Score: {credit_score}
- Loan Type: {loan_type}

Rules Passed:
{rules_passed_str}

Rules Failed:
{rules_failed_str}

Decision: {decision}

Please provide the explanation:"""
        
        messages = [
            SystemMessage(content=system_message),
            HumanMessage(content=user_message)
        ]
        
        response = self.llm.invoke(messages)
        return response.content


# Test the eligibility checker
if __name__ == "__main__":
    print("Testing Loan Eligibility Checker")
    print("="*50 + "\n")
    
    checker = LoanEligibilityChecker()
    
    # Test case 1: Eligible applicant
    print("Test Case 1: Eligible Applicant")
    print("-" * 50)
    applicant1 = {
        "name": "John",
        "age": 30,
        "salary": 60000,
        "loanAmount": 500000,
        "creditScore": 750,
        "loanType": "personal"
    }
    
    result1 = checker.check_eligibility(applicant1)
    print(f"Status: {'ELIGIBLE' if result1['eligible'] else 'NOT ELIGIBLE'}")
    print("\nExplanation:")
    print(result1['explanation'])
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
        "loanType": "personal"
    }
    
    result2 = checker.check_eligibility(applicant2)
    print(f"Status: {'ELIGIBLE' if result2['eligible'] else 'NOT ELIGIBLE'}")
    print("\nExplanation:")
    print(result2['explanation'])
    print("\n" + "="*50 + "\n")
    
    # Test case 3: Home loan
    print("Test Case 3: Home Loan Application")
    print("-" * 50)
    applicant3 = {
        "name": "Mike",
        "age": 35,
        "salary": 80000,
        "loanAmount": 4000000,
        "creditScore": 780,
        "loanType": "home"
    }
    
    result3 = checker.check_eligibility(applicant3)
    print(f"Status: {'ELIGIBLE' if result3['eligible'] else 'NOT ELIGIBLE'}")
    print("\nExplanation:")
    print(result3['explanation'])