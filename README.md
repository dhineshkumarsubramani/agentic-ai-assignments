# 🏦 Intelligent Loan Eligibility Assistant

An AI-powered loan eligibility assistant built with LangChain that helps customers with loan-related queries, eligibility checks, and personalized recommendations.

## Features

### 1. **Loan Policy Q&A (RAG)**
- Upload and query bank policy documents
- Answer questions about eligibility criteria, interest rates, required documents
- Uses Retrieval Augmented Generation for accurate responses

### 2. **Loan Eligibility Checker**
- Check eligibility based on business rules
- Validates age, salary, credit score, and loan amount
- Provides detailed explanations for approval/rejection

### 3. **Personalized Recommendations**
- Get tailored advice for improving eligibility
- Actionable steps to get better loan terms
- Specific recommendations based on applicant profile

### 4. **LangChain Agent**
- Combines all tools into a unified assistant
- Intelligent routing to appropriate tools
- Context-aware responses

### 5. **Conversation Memory (Bonus)**
- Remembers applicant details across conversations
- Provides contextual responses
- Maintains conversation history

## Technology Stack

- **LLM**: Claude Haiku via OpenAI-compatible API
- **Framework**: LangChain
- **Vector DB**: FAISS
- **Frontend**: Streamlit
- **Backend**: Python
- **Embeddings**: OpenAIEmbeddings

## Project Structure

```
loan-eligibility-assistant/
├── documents/                    # Policy documents
│   ├── personal_loan_policy.txt
│   ├── home_loan_policy.txt
│   ├── credit_score_guidelines.txt
│   └── required_documents.txt
├── data/                         # Vector store storage
├── src/                          # Source code
│   ├── rag_system.py            # RAG implementation
│   ├── eligibility_checker.py   # Eligibility rules engine
│   ├── recommendation_system.py # Recommendation engine
│   ├── loan_agent.py            # LangChain agent
│   └── loan_agent_with_memory.py # Agent with conversation memory
├── app.py                        # Streamlit frontend
├── demo.py                       # System demonstration script
├── test_system.py                # Comprehensive test suite
├── requirements.txt              # Python dependencies
├── QUICK_START.md                # 5-minute setup guide
├── HOW_TO_USE.md                 # Comprehensive user manual
├── SHOWCASE_GUIDE.md             # Demo and presentation guide
├── PROJECT_SUMMARY.md            # Project completion summary
└── README.md                     # This file
```

## Documentation

This project includes comprehensive documentation for different needs:

- **📖 [QUICK_START.md](QUICK_START.md)** - Get started in 5 minutes
- **📚 [HOW_TO_USE.md](HOW_TO_USE.md)** - Complete user manual with detailed instructions
- **🎭 [SHOWCASE_GUIDE.md](SHOWCASE_GUIDE.md)** - How to demonstrate the system to stakeholders
- **📊 [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Technical overview and completion status
- **🧪 [demo.py](demo.py)** - Interactive system demonstration

### Documentation Quick Guide

**New to the project?** Start with [QUICK_START.md](QUICK_START.md)

**Want to learn all features?** Read [HOW_TO_USE.md](HOW_TO_USE.md)

**Need to present to others?** Follow [SHOWCASE_GUIDE.md](SHOWCASE_GUIDE.md)

**Interested in technical details?** See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

**Just want to see it work?** Run `python demo.py`

## Installation

### Prerequisites
- Python 3.8 or higher
- ANTHROPIC_API_KEY in environment variables

### Setup

1. **Clone or navigate to the project directory**
```bash
cd loan-eligibility-assistant
```

2. **Create a virtual environment**
```bash
python -m venv venv
```

3. **Activate the virtual environment**
- Windows:
```bash
venv\Scripts\activate
```
- Mac/Linux:
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Configure environment variables**
Create a `.env` file in the parent directory (`claudeapitest/.env`) with:
```
ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

### Quick Demo (Recommended First Step)
```bash
python demo.py
```
This will show you how the entire system works with sample data.

### Running Individual Components

**Test RAG System:**
```bash
cd src
python rag_system.py
```

**Test Eligibility Checker:**
```bash
cd src
python eligibility_checker.py
```

**Test Recommendation System:**
```bash
cd src
python recommendation_system.py
```

**Test Loan Agent:**
```bash
cd src
python loan_agent.py
```

**Test Loan Agent with Memory:**
```bash
cd src
python loan_agent_with_memory.py
```

### Running the Streamlit App

1. **Navigate to the project directory**
```bash
cd loan-eligibility-assistant
```

2. **Run the Streamlit app**
```bash
streamlit run app.py
```

3. **Open your browser**
Navigate to `http://localhost:8501`

## Streamlit App Features

### Chat Assistant
- Interactive chat interface
- Ask any loan-related questions
- Context-aware responses

### Eligibility Checker
- Input applicant details
- Get instant eligibility results
- Detailed criteria breakdown
- AI-powered explanations

### Policy Q&A
- Search policy documents
- Get accurate answers
- Source citations included

### Recommendations
- Personalized advice
- Actionable improvement steps
- Tailored to your profile

## Sample Questions to Test

1. What is the minimum salary required for a personal loan?
2. Is a customer with salary ₹50,000 and credit score 720 eligible for a ₹4 lakh loan?
3. Why was the loan rejected?
4. What documents are required?
5. How can the applicant improve eligibility?

## Business Rules

### Eligibility Criteria
- **Age**: >= 21 years
- **Salary**: >= ₹30,000 (personal), >= ₹40,000 (home)
- **Credit Score**: >= 700
- **Loan Amount**: <= 10 × Monthly Salary

### Credit Score Categories
- **Excellent** (800-850): Best rates, maximum eligibility
- **Very Good** (750-799): Competitive rates
- **Good** (700-749): Standard rates
- **Fair** (650-699): Higher rates, reduced amounts
- **Poor** (550-649): Low approval probability
- **Very Poor** (300-549): Likely rejection

## API Configuration

The system uses Claude Haiku via a custom API endpoint. Update the base URL in the source files if needed:

```python
base_url = "https://llmgwext-wp.tekstac.com/v1"
```

## Troubleshooting

**Common Issues:**

1. **API Key Error**: Ensure ANTHROPIC_API_KEY is set in `.env` file
2. **Import Errors**: Make sure all dependencies are installed
3. **Vector Store Errors**: Delete `data/vector_store` and re-run RAG system
4. **Streamlit Issues**: Clear cache with `streamlit cache clear`

## Development

### Adding New Policy Documents
1. Add text files to `documents/` directory
2. Update document list in `rag_system.py`
3. Re-run RAG system to rebuild vector store

### Modifying Business Rules
Edit `eligibility_checker.py` to modify:
- Age requirements
- Salary thresholds
- Credit score criteria
- Loan amount limits

### Customizing Prompts
Modify prompt templates in individual component files to change:
- Response tone
- Output format
- Level of detail

## Learning Outcomes

By working with this project, you'll learn:
- LangChain fundamentals
- Retrieval Augmented Generation (RAG)
- Prompt Engineering
- Tools and Agents
- Vector Databases
- Conversation Memory
- BFSI use case implementation
- Streamlit app development

## License

This is a demonstration project for educational purposes.

## Support

For issues or questions, please refer to the LangChain documentation or Claude API documentation.

---

**Note**: This is a demonstration system. Actual loan approvals are subject to bank policies and verification processes.