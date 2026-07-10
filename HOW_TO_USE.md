# Loan Eligibility Assistant - User Guide

## 📚 Complete User Manual

This guide explains how to use the Intelligent Loan Eligibility Assistant step by step.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher installed
- ANTHROPIC_API_KEY configured
- Internet connection for API calls

### Installation Steps

#### 1. Navigate to Project Directory
```bash
cd loan-eligibility-assistant
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Configure API Key
Create or edit `.env` file in the parent directory:
```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

#### 4. Verify Installation
```bash
python demo.py
```
You should see the system demonstration run successfully.

---

## 🎯 Launching the Application

### Option 1: Streamlit Web Interface (Recommended)

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Option 2: Individual Component Testing

```bash
cd src
python rag_system.py              # Test RAG system
python eligibility_checker.py     # Test eligibility checker
python recommendation_system.py   # Test recommendation system
python loan_agent.py              # Test complete agent
python loan_agent_with_memory.py  # Test agent with memory
```

---

## 📱 Using the Streamlit Interface

### Overview of Features

The Streamlit app has 4 main sections accessible via the sidebar:

1. **Chat Assistant** - Natural language Q&A
2. **Eligibility Checker** - Form-based eligibility validation
3. **Policy Q&A** - Search policy documents
4. **Recommendations** - Personalized advice

---

## 💬 Feature 1: Chat Assistant

### Purpose
Ask any loan-related questions in natural language and get instant answers.

### How to Use

#### Step 1: Navigate to Chat Assistant
- Click on "Chat Assistant" in the sidebar
- Wait for the system to initialize (first time may take 10-15 seconds)

#### Step 2: Ask Questions
Type your question in the chat input box at the bottom.

**Example Questions**:
```
"What is the minimum salary required for a personal loan?"
"What documents do I need for a home loan?"
"How can I improve my credit score?"
"What interest rates do you offer for good credit?"
```

#### Step 3: Review Responses
The AI will provide detailed answers with:
- Direct response to your question
- Relevant information from policy documents
- Source citations where applicable

#### Step 4: Follow-up Questions
Continue the conversation by asking follow-up questions. The system maintains context.

**Example Conversation**:
```
You: What is the minimum salary for a personal loan?
AI: The minimum monthly salary required for a personal loan is ₹30,000.

You: What about for a home loan?
AI: For a home loan, the minimum monthly salary requirement is ₹40,000.

You: Why is it higher?
AI: Home loans involve larger amounts and longer tenures, so we require 
higher income stability. The ₹40,000 threshold ensures applicants can 
manage the larger EMIs comfortably over 15-30 years.
```

### Tips for Best Results
- Be specific in your questions
- Ask one question at a time
- Use complete sentences
- Provide context when relevant
- Follow up if you need clarification

### Clearing Chat History
Click the "Clear Chat" button to start a new conversation.

---

## ✅ Feature 2: Eligibility Checker

### Purpose
Check if you or a customer is eligible for a loan based on bank policies.

### How to Use

#### Step 1: Navigate to Eligibility Checker
- Click on "Eligibility Checker" in the sidebar

#### Step 2: Enter Applicant Information

**Personal Information**:
- **Full Name**: Enter the applicant's complete name
- **Age**: Enter age in years (18-100)
- **Monthly Salary**: Enter monthly salary in ₹ (e.g., 50000)
- **Loan Amount**: Enter desired loan amount in ₹ (e.g., 500000)
- **Credit Score**: Enter credit score (300-850)
- **Loan Type**: Select "Personal Loan" or "Home Loan"

#### Step 3: Click "Check Eligibility"
The system will process the information and display results.

#### Step 4: Review Results

**If Eligible**:
- Green success message
- List of passed criteria with checkmarks
- Detailed explanation from AI
- Link to recommendations

**If Not Eligible**:
- Red rejection message
- List of failed criteria with X marks
- Detailed explanation of why
- Suggestions for improvement

### Understanding the Results

**Criteria Checked**:
1. **Age**: Must be 21 years or older
2. **Salary**: ₹30,000+ (personal), ₹40,000+ (home)
3. **Credit Score**: 700 or higher
4. **Loan Amount**: Must not exceed 10x monthly salary

**Sample Output for Eligible Applicant**:
```
ELIGIBILITY STATUS: ELIGIBLE FOR LOAN

Rules Passed:
✓ Age criteria satisfied (30 >= 21)
✓ Salary criteria satisfied (₹60,000 >= ₹30,000)
✓ Credit score acceptable (750 >= 700)
✓ Loan amount within limit (₹500,000 <= ₹600,000)

Explanation:
Based on the information provided, John meets all the eligibility criteria
for a personal loan. His age of 30 years meets our minimum requirement of
21 years. With a monthly salary of ₹60,000, he exceeds our minimum income
threshold of ₹30,000. His credit score of 750 is excellent and qualifies
him for preferential interest rates. The requested loan amount of ₹500,000
is well within our limit of 10 times his monthly salary (₹600,000).
```

### Common Use Cases

**Use Case 1: Self-Check**
```
1. Enter your personal information
2. See if you qualify before applying
3. Get personalized recommendations
```

**Use Case 2: Customer Service**
```
1. Enter customer details during consultation
2. Provide instant eligibility feedback
3. Suggest improvements if not eligible
```

**Use Case 3: Pre-Approval**
```
1. Check multiple scenarios
2. Find optimal loan amount
3. Plan application strategy
```

---

## 📚 Feature 3: Policy Q&A

### Purpose
Search and query bank policy documents to get accurate information about loans, requirements, and procedures.

### How to Use

#### Step 1: Navigate to Policy Q&A
- Click on "Policy Q&A" in the sidebar

#### Step 2: Ask Your Question
Type your question in the text input field.

**Example Questions**:
```
"What is the processing fee for personal loans?"
"What is the maximum tenure for a home loan?"
"What happens if I miss an EMI payment?"
"Do you offer prepayment options?"
```

#### Step 3: Get Answer
Click "Get Answer" to receive:
- Direct answer from policy documents
- Relevant policy sections
- Source document reference

#### Step 4: Use Sample Questions (Optional)
Click on any sample question button to see example queries:
- What is the minimum salary required for a personal loan?
- What credit score is needed for a home loan?
- What documents are required for a loan application?
- What are the interest rates for different credit scores?
- What is the maximum loan amount I can get?

### Understanding Policy Answers

**Answer Components**:
1. **Direct Answer**: Clear response to your question
2. **Supporting Details**: Additional relevant information
3. **Source Citation**: Reference to the specific policy document
4. **Related Information**: Context that might be helpful

**Sample Answer**:
```
Question: What is the processing fee for personal loans?

Answer: The processing fee for personal loans is 1% of the loan amount 
plus GST, with a minimum fee of ₹1,000 and maximum fee of ₹10,000.

For example:
- Loan amount ₹100,000 → Processing fee ₹1,000 + GST
- Loan amount ₹500,000 → Processing fee ₹5,000 + GST
- Loan amount ₹1,000,000 → Processing fee ₹10,000 + GST (capped at maximum)

Source: personal_loan_policy.txt
```

### Tips for Effective Policy Queries
- Be specific about the loan type (personal/home)
- Include relevant context (credit score, loan amount)
- Ask about specific aspects (interest rates, fees, documents)
- Use policy terminology when possible

---

## 💡 Feature 4: Recommendations

### Purpose
Get personalized recommendations to improve loan eligibility or get better terms based on your specific profile.

### How to Use

#### Method 1: After Eligibility Check (Automatic)

1. Complete an eligibility check first
2. The system automatically stores your information
3. Navigate to Recommendations page
4. Click "Generate Recommendations"
5. Receive personalized advice based on your profile

#### Method 2: Direct Entry

1. Navigate to Recommendations page
2. Enter your information manually:
   - Full Name
   - Age
   - Monthly Salary
   - Loan Amount
   - Credit Score
   - Loan Type
   - Eligibility Status (select from dropdown)
3. Click "Generate Recommendations"

### Understanding Recommendations

**Recommendation Components**:

**1. Eligibility Status**
Clear statement of your current eligibility

**2. Specific Recommendations**
Actionable steps tailored to your situation:
- Improve credit score
- Increase income
- Reduce existing debt
- Choose appropriate loan amount

**3. Next Steps**
Concrete actions to take:
- Timeframe for improvements
- Documentation to prepare
- When to reapply
- Alternative options

**4. Additional Tips**
General financial advice:
- Credit building strategies
- Income optimization
- Debt management
- Financial planning

### Sample Recommendation Output

```
ELIGIBILITY STATUS: NOT ELIGIBLE FOR LOAN

RECOMMENDATIONS:
1. Improve your credit score above 700 by paying bills on time and reducing 
   credit card utilization
2. Increase your monthly income through career advancement or additional 
   income sources
3. Reduce the loan amount to ₹300,000 to meet the 10x salary requirement
4. Wait 3-6 months for credit score improvement before reapplying

NEXT STEPS:
- Review your credit report for errors (immediate)
- Pay all bills on time for next 6 months (ongoing)
- Reduce credit card balances below 30% of limit (within 2 months)
- Consider a smaller loan amount or wait for salary increase (3-6 months)

ADDITIONAL TIPS:
- Maintain stable employment for at least 2 years
- Avoid applying for multiple loans simultaneously
- Build an emergency fund to show financial stability
- Consider a co-applicant with strong credit profile
```

### Using Recommendations Effectively

**If Currently Eligible**:
- Focus on getting better interest rates
- Improve terms and conditions
- Prepare documentation faster
- Negotiate from position of strength

**If Not Currently Eligible**:
- Follow improvement timeline
- Track progress regularly
- Reapply when criteria met
- Consider alternative loan products

---

## 🔄 Advanced Features

### Conversation Memory

The system remembers information across conversations:

**How It Works**:
```python
# First interaction
User: "My name is John and I earn ₹50,000 per month"
System: [Acknowledges and stores information]

# Later interaction
User: "What loan amount can I get?"
System: "Based on your salary of ₹50,000, you can get up to ₹500,000"
```

**Benefits**:
- No need to repeat information
- Contextual responses
- Personalized experience
- Efficient conversations

### Multi-Scenario Analysis

Compare different loan scenarios:

**Example**:
```python
Scenario 1: Personal loan, ₹5,00,000, current credit score
Scenario 2: Personal loan, ₹3,00,000, improved credit score
Scenario 3: Home loan, ₹20,00,000, with co-applicant
```

Compare results to make informed decisions.

---

## 🛠️ Troubleshooting

### Common Issues and Solutions

#### Issue 1: "API Key Not Found"
**Solution**: 
- Check `.env` file exists in parent directory
- Verify ANTHROPIC_API_KEY is set correctly
- Ensure no extra spaces in the key

#### Issue 2: Slow Response Times
**Solution**:
- First run takes longer (model loading)
- Check internet connection
- Try during off-peak hours
- Clear browser cache

#### Issue 3: "Module Not Found" Errors
**Solution**:
```bash
pip install -r requirements.txt
pip install --upgrade pip
```

#### Issue 4: Streamlit Won't Start
**Solution**:
```bash
streamlit cache clear
streamlit run app.py --server.port 8501
```

#### Issue 5: Inaccurate Eligibility Results
**Solution**:
- Verify all information entered correctly
- Check if loan type selected matches intent
- Review business rules in documentation
- Contact support if results seem incorrect

---

## 📊 Best Practices

### For Individual Users

1. **Start with Self-Assessment**
   - Use eligibility checker first
   - Understand your current standing
   - Get personalized recommendations

2. **Improve Before Applying**
   - Follow recommendation timeline
   - Monitor credit score changes
   - Prepare documentation in advance

3. **Compare Options**
   - Try different loan amounts
   - Compare personal vs home loans
   - Consider different tenures

### For Bank Staff

1. **Use for Initial Screening**
   - Quick eligibility checks
   - Reduce manual work
   - Focus on complex cases

2. **Educate Customers**
   - Explain results clearly
   - Provide improvement path
   - Set realistic expectations

3. **Track Patterns**
   - Monitor common rejection reasons
   - Identify policy gaps
   - Improve customer education

---

## 📈 Performance Tips

### Optimize Your Experience

1. **Use Specific Questions**
   - Better than general queries
   - Faster, more accurate responses

2. **Provide Complete Information**
   - All relevant details
   - Accurate figures
   - Correct loan type

3. **Follow Recommendation Timeline**
   - Don't rush applications
   - Allow time for improvements
   - Reapply when ready

4. **Use Conversation Memory**
   - Build on previous interactions
   - Maintain context
   - Avoid repetition

---

## 🔒 Security and Privacy

### Data Handling

**What We Store**:
- Conversation history (in memory only)
- Applicant information (during session)
- No personal data persisted

**What We Don't Store**:
- Financial account numbers
- Passwords or sensitive data
- Permanent personal records

**Best Practices**:
- Don't enter sensitive information
- Clear conversation after use
- Use secure internet connection
- Report any suspicious activity

---

## 📞 Support and Help

### Getting Assistance

**Common Issues**: See Troubleshooting section above

**Technical Problems**:
- Check error messages carefully
- Review logs for details
- Ensure all dependencies installed

**Feature Requests**:
- Note desired functionality
- Explain use case
- Contact development team

**Contact Information**:
- Email: support@loan-assistant.com
- Documentation: README.md
- Demo: python demo.py

---

## 🎓 Learning Resources

### Understanding the Technology

**For Technical Users**:
- LangChain Documentation: https://python.langchain.com/
- FAISS Documentation: https://faiss.ai/
- Streamlit Documentation: https://docs.streamlit.io/

**For Business Users**:
- AI in Banking Industry Reports
- Digital Transformation Case Studies
- Customer Experience Best Practices

---

## 📝 Quick Reference Card

### Keyboard Shortcuts (Streamlit)
- `Ctrl + Enter`: Run current cell
- `Alt + Enter`: Run and add new cell
- `Ctrl + /`: Comment/uncomment

### Common Commands
```bash
# Start application
streamlit run app.py

# Run demo
python demo.py

# Test components
cd src
python [component_name].py

# Clear cache
streamlit cache clear
```

### Quick Eligibility Check
1. Age: >= 21
2. Salary: >= ₹30,000 (personal), >= ₹40,000 (home)
3. Credit Score: >= 700
4. Loan Amount: <= 10x monthly salary

---

## 🚀 Next Steps

### For New Users
1. Complete the demo: `python demo.py`
2. Try the Streamlit app: `streamlit run app.py`
3. Test eligibility checker with your details
4. Explore policy Q&A with common questions
5. Get personalized recommendations

### For Advanced Users
1. Review source code in `src/` directory
2. Customize business rules in `eligibility_checker.py`
3. Modify prompts in individual components
4. Add new policy documents to `documents/`
5. Integrate with existing systems

### For Organizations
1. Deploy to internal servers
2. Configure enterprise authentication
3. Set up monitoring and logging
4. Train staff on usage
5. Establish support processes

---

This user guide provides comprehensive instructions for using all features of the Loan Eligibility Assistant. Start with the demo, then explore each feature systematically to get the most value from the system.