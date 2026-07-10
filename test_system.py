"""
Comprehensive Test Script for Loan Eligibility Assistant
Tests all components individually and together
"""

import sys
import os

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_rag_system():
    """Test the RAG system."""
    print("\n" + "="*70)
    print("TESTING RAG SYSTEM")
    print("="*70 + "\n")
    
    try:
        from rag_system import LoanPolicyRAG
        
        print("Initializing RAG System...")
        rag = LoanPolicyRAG()
        
        test_questions = [
            "What is the minimum salary required for a personal loan?",
            "What credit score is needed for a home loan?",
            "What documents are required for a loan application?"
        ]
        
        for i, question in enumerate(test_questions, 1):
            print(f"\nQuestion {i}: {question}")
            print("-" * 70)
            answer = rag.query(question)
            print(answer)
        
        print("\n✅ RAG System Test Passed!")
        return True
        
    except Exception as e:
        print(f"\n❌ RAG System Test Failed: {str(e)}")
        return False

def test_eligibility_checker():
    """Test the eligibility checker."""
    print("\n" + "="*70)
    print("TESTING ELIGIBILITY CHECKER")
    print("="*70 + "\n")
    
    try:
        from eligibility_checker import LoanEligibilityChecker
        
        print("Initializing Eligibility Checker...")
        checker = LoanEligibilityChecker()
        
        test_cases = [
            {
                "name": "Eligible Applicant",
                "data": {
                    "name": "John",
                    "age": 30,
                    "salary": 60000,
                    "loanAmount": 500000,
                    "creditScore": 750,
                    "loanType": "personal"
                },
                "expected_eligible": True
            },
            {
                "name": "Ineligible Applicant",
                "data": {
                    "name": "Jane",
                    "age": 20,
                    "salary": 25000,
                    "loanAmount": 300000,
                    "creditScore": 650,
                    "loanType": "personal"
                },
                "expected_eligible": False
            }
        ]
        
        for test_case in test_cases:
            print(f"\nTest Case: {test_case['name']}")
            print("-" * 70)
            result = checker.check_eligibility(test_case['data'])
            
            actual_eligible = result['eligible']
            expected_eligible = test_case['expected_eligible']
            
            print(f"Expected: {'ELIGIBLE' if expected_eligible else 'NOT ELIGIBLE'}")
            print(f"Actual: {'ELIGIBLE' if actual_eligible else 'NOT ELIGIBLE'}")
            
            if actual_eligible == expected_eligible:
                print("✅ Test case passed!")
            else:
                print("❌ Test case failed!")
                return False
        
        print("\n✅ Eligibility Checker Test Passed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Eligibility Checker Test Failed: {str(e)}")
        return False

def test_recommendation_system():
    """Test the recommendation system."""
    print("\n" + "="*70)
    print("TESTING RECOMMENDATION SYSTEM")
    print("="*70 + "\n")
    
    try:
        from recommendation_system import RecommendationSystem
        
        print("Initializing Recommendation System...")
        recommender = RecommendationSystem()
        
        test_cases = [
            {
                "name": "Eligible Applicant",
                "data": {
                    "name": "John",
                    "age": 30,
                    "salary": 60000,
                    "loanAmount": 500000,
                    "creditScore": 750,
                    "loanType": "personal",
                    "eligible": True
                }
            },
            {
                "name": "Ineligible Applicant",
                "data": {
                    "name": "Jane",
                    "age": 20,
                    "salary": 25000,
                    "loanAmount": 300000,
                    "creditScore": 650,
                    "loanType": "personal",
                    "eligible": False
                }
            }
        ]
        
        for test_case in test_cases:
            print(f"\nTest Case: {test_case['name']}")
            print("-" * 70)
            recommendations = recommender.get_recommendations(test_case['data'])
            print(recommendations[:500] + "...")  # Print first 500 chars
        
        print("\n✅ Recommendation System Test Passed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Recommendation System Test Failed: {str(e)}")
        return False

def test_loan_agent():
    """Test the loan agent."""
    print("\n" + "="*70)
    print("TESTING LOAN AGENT")
    print("="*70 + "\n")
    
    try:
        from loan_agent import LoanAgent
        
        print("Initializing Loan Agent...")
        agent = LoanAgent()
        
        test_queries = [
            "What is the minimum salary required for a personal loan?",
            "What documents are required for a home loan?"
        ]
        
        for i, query in enumerate(test_queries, 1):
            print(f"\nQuery {i}: {query}")
            print("-" * 70)
            response = agent.query(query)
            print(response[:500] + "...")  # Print first 500 chars
        
        print("\n✅ Loan Agent Test Passed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Loan Agent Test Failed: {str(e)}")
        return False

def test_loan_agent_with_memory():
    """Test the loan agent with memory."""
    print("\n" + "="*70)
    print("TESTING LOAN AGENT WITH MEMORY")
    print("="*70 + "\n")
    
    try:
        from loan_agent_with_memory import LoanAgentWithMemory
        
        print("Initializing Loan Agent with Memory...")
        agent = LoanAgentWithMemory()
        
        conversation = [
            "Hi, I'm John and I want to apply for a personal loan.",
            "I'm 30 years old and my monthly salary is ₹60,000.",
            "My credit score is 750 and I want to borrow ₹5 lakhs.",
            "Am I eligible for this loan?"
        ]
        
        for i, query in enumerate(conversation, 1):
            print(f"\nTurn {i}: {query}")
            print("-" * 70)
            response = agent.chat(query)
            print(response[:300] + "...")  # Print first 300 chars
        
        # Check memory
        context = agent.get_applicant_context()
        print(f"\nApplicant Context in Memory: {context}")
        
        if context:
            print("\n✅ Loan Agent with Memory Test Passed!")
            return True
        else:
            print("\n❌ Loan Agent with Memory Test Failed: No context stored")
            return False
        
    except Exception as e:
        print(f"\n❌ Loan Agent with Memory Test Failed: {str(e)}")
        return False

def main():
    """Run all tests."""
    print("\n" + "="*70)
    print("COMPREHENSIVE TEST SUITE FOR LOAN ELIGIBILITY ASSISTANT")
    print("="*70)
    
    results = {
        "RAG System": test_rag_system(),
        "Eligibility Checker": test_eligibility_checker(),
        "Recommendation System": test_recommendation_system(),
        "Loan Agent": test_loan_agent(),
        "Loan Agent with Memory": test_loan_agent_with_memory()
    }
    
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70 + "\n")
    
    for component, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{component}: {status}")
    
    total_tests = len(results)
    passed_tests = sum(results.values())
    
    print(f"\nTotal: {passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print("\n🎉 All tests passed successfully!")
        return 0
    else:
        print(f"\n⚠️ {total_tests - passed_tests} test(s) failed")
        return 1

if __name__ == "__main__":
    exit(main())