"""
Streamlit Frontend for Loan Eligibility Assistant
"""

import streamlit as st
import sys
import os

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from loan_agent_simple import SimpleLoanAgent as LoanAgent
from eligibility_checker import LoanEligibilityChecker
from recommendation_system import RecommendationSystem

# Page configuration
st.set_page_config(
    page_title="Loan Eligibility Assistant",
    page_icon="🏦",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'applicant_info' not in st.session_state:
    st.session_state.applicant_info = {}

def initialize_agent():
    """Initialize the loan agent."""
    if st.session_state.agent is None:
        with st.spinner("Initializing Loan Assistant..."):
            try:
                st.session_state.agent = LoanAgent()
                st.success("Loan Assistant initialized successfully!")
            except Exception as e:
                st.error(f"Error initializing agent: {str(e)}")
                return False
    return True

def main():
    """Main function for the Streamlit app."""
    
    # Header
    st.markdown('<h1 class="main-header">🏦 Loan Eligibility Assistant</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Initialize agent
    if not initialize_agent():
        st.warning("Please ensure your API key is configured correctly in the .env file.")
        return
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Select Feature",
        ["Chat Assistant", "Eligibility Checker", "Policy Q&A", "Recommendations"]
    )
    
    # Page 1: Chat Assistant
    if page == "Chat Assistant":
        st.header("💬 Chat with Loan Assistant")
        st.markdown("Ask any questions about loans, eligibility, policies, or get personalized advice.")
        
        # Display chat history
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask about loans..."):
            # Add user message to chat history
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get agent response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = st.session_state.agent.query(prompt)
                    st.markdown(response)
            
            # Add assistant response to chat history
            st.session_state.chat_history.append({"role": "assistant", "content": response})
        
        # Clear chat button
        if st.button("Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Page 2: Eligibility Checker
    elif page == "Eligibility Checker":
        st.header("✅ Loan Eligibility Checker")
        st.markdown("Check if you're eligible for a loan based on our policy criteria.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Full Name", value="")
            age = st.number_input("Age", min_value=18, max_value=100, value=30)
            salary = st.number_input("Monthly Salary (₹)", min_value=0, value=50000, step=1000)
        
        with col2:
            loan_amount = st.number_input("Loan Amount (₹)", min_value=0, value=500000, step=10000)
            credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=700)
            loan_type = st.selectbox("Loan Type", ["Personal Loan", "Home Loan"])
        
        if st.button("Check Eligibility"):
            if not name:
                st.error("Please enter your name")
            else:
                with st.spinner("Checking eligibility..."):
                    try:
                        applicant_data = {
                            "name": name,
                            "age": age,
                            "salary": salary,
                            "loanAmount": loan_amount,
                            "creditScore": credit_score,
                            "loanType": loan_type.lower().replace(" ", "")
                        }
                        
                        checker = LoanEligibilityChecker()
                        result = checker.check_eligibility(applicant_data)
                        
                        # Store applicant info for recommendations
                        applicant_data['eligible'] = result['eligible']
                        st.session_state.applicant_info = applicant_data
                        
                        # Display results
                        if result['eligible']:
                            st.markdown('<div class="success-box">', unsafe_allow_html=True)
                            st.success("🎉 Congratulations! You are ELIGIBLE for this loan.")
                            st.markdown('</div>', unsafe_allow_html=True)
                        else:
                            st.markdown('<div class="error-box">', unsafe_allow_html=True)
                            st.error("❌ Sorry, you are NOT ELIGIBLE for this loan at this time.")
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Display rules
                        st.subheader("Criteria Check")
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write("**✅ Passed Criteria:**")
                            for rule in result['rules_passed']:
                                st.write(f"• {rule}")
                        
                        with col2:
                            st.write("**❌ Failed Criteria:**")
                            for rule in result['rules_failed']:
                                st.write(f"• {rule}")
                            if not result['rules_failed']:
                                st.write("• None")
                        
                        # Display explanation
                        st.subheader("Detailed Explanation")
                        st.info(result['explanation'])
                        
                    except Exception as e:
                        st.error(f"Error checking eligibility: {str(e)}")
    
    # Page 3: Policy Q&A
    elif page == "Policy Q&A":
        st.header("📚 Loan Policy Q&A")
        st.markdown("Ask questions about our loan policies, interest rates, required documents, and more.")
        
        question = st.text_input("Your Question:", placeholder="e.g., What is the minimum salary required for a personal loan?")
        
        if st.button("Get Answer") and question:
            with st.spinner("Searching policy documents..."):
                try:
                    response = st.session_state.agent.rag_system.query(question)
                    st.success("Answer:")
                    st.write(response)
                except Exception as e:
                    st.error(f"Error getting answer: {str(e)}")
        
        # Sample questions
        st.subheader("Sample Questions")
        sample_questions = [
            "What is the minimum salary required for a personal loan?",
            "What credit score is needed for a home loan?",
            "What documents are required for a loan application?",
            "What are the interest rates for different credit scores?",
            "What is the maximum loan amount I can get?"
        ]
        
        for q in sample_questions:
            if st.button(q, key=q):
                st.session_state['policy_question'] = q
                st.rerun()
        
        if 'policy_question' in st.session_state:
            with st.spinner("Searching policy documents..."):
                try:
                    response = st.session_state.agent.rag_system.query(st.session_state['policy_question'])
                    st.success("Answer:")
                    st.write(response)
                    del st.session_state['policy_question']
                except Exception as e:
                    st.error(f"Error getting answer: {str(e)}")
    
    # Page 4: Recommendations
    elif page == "Recommendations":
        st.header("💡 Personalized Recommendations")
        st.markdown("Get personalized recommendations to improve your loan eligibility or get better terms.")
        
        # Check if we have applicant info from eligibility checker
        if st.session_state.applicant_info:
            st.info("Using information from Eligibility Checker")
            
            if st.button("Generate Recommendations"):
                with st.spinner("Generating personalized recommendations..."):
                    try:
                        recommender = RecommendationSystem()
                        recommendations = recommender.get_recommendations(st.session_state.applicant_info)
                        st.markdown(recommendations)
                    except Exception as e:
                        st.error(f"Error generating recommendations: {str(e)}")
        else:
            st.info("Please use the Eligibility Checker first, or enter your details below:")
            
            col1, col2 = st.columns(2)
            
            with col1:
                name = st.text_input("Full Name", value="")
                age = st.number_input("Age", min_value=18, max_value=100, value=30)
                salary = st.number_input("Monthly Salary (₹)", min_value=0, value=50000, step=1000)
            
            with col2:
                loan_amount = st.number_input("Loan Amount (₹)", min_value=0, value=500000, step=10000)
                credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=700)
                loan_type = st.selectbox("Loan Type", ["Personal Loan", "Home Loan"])
                eligible = st.selectbox("Eligibility Status", ["Unknown", "Eligible", "Not Eligible"])
            
            if st.button("Generate Recommendations"):
                if not name:
                    st.error("Please enter your name")
                else:
                    with st.spinner("Generating personalized recommendations..."):
                        try:
                            applicant_data = {
                                "name": name,
                                "age": age,
                                "salary": salary,
                                "loanAmount": loan_amount,
                                "creditScore": credit_score,
                                "loanType": loan_type.lower().replace(" ", ""),
                                "eligible": eligible == "Eligible"
                            }
                            
                            recommender = RecommendationSystem()
                            recommendations = recommender.get_recommendations(applicant_data)
                            st.markdown(recommendations)
                            
                        except Exception as e:
                            st.error(f"Error generating recommendations: {str(e)}")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🏦 Loan Eligibility Assistant | Powered by LangChain & Claude Haiku</p>
        <p style='font-size: 0.8rem;'>This is a demonstration system. Actual loan approvals are subject to bank policies and verification.</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()