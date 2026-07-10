"""
LangChain Agent for Loan Eligibility Assistant
Combines RAG, Eligibility Checker, and Recommendation System
"""

import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain import hub
from langchain_core.prompts import PromptTemplate
from rag_system import LoanPolicyRAG
from eligibility_checker import LoanEligibilityChecker
from recommendation_system import RecommendationSystem

# Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

class LoanAgent:
    def __init__(self):
        """
        Initialize the loan agent with all tools.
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
        
        # Initialize components
        self.rag_system = LoanPolicyRAG()
        self.eligibility_checker = LoanEligibilityChecker()
        self.recommendation_system = RecommendationSystem()
        
        # Create tools
        self.tools = self._create_tools()
        
        # Create agent
        self.agent = self._create_agent()
    
    def _create_tools(self):
        """
        Create tools for the agent.
        """
        def policy_qa_tool(question):
            """Answer questions about loan policies."""
            try:
                answer = self.rag_system.query(question)
                return answer
            except Exception as e:
                return f"Error answering policy question: {str(e)}"
        
        def eligibility_check_tool(applicant_json):
            """Check loan eligibility based on applicant data."""
            try:
                applicant_data = json.loads(applicant_json)
                result = self.eligibility_checker.check_eligibility(applicant_data)
                
                output = f"Eligibility Status: {'ELIGIBLE' if result['eligible'] else 'NOT ELIGIBLE'}\n\n"
                output += "Rules Passed:\n"
                for rule in result['rules_passed']:
                    output += f"✓ {rule}\n"
                output += "\nRules Failed:\n"
                for rule in result['rules_failed']:
                    output += f"✗ {rule}\n"
                output += f"\nExplanation:\n{result['explanation']}"
                
                return output
            except Exception as e:
                return f"Error checking eligibility: {str(e)}"
        
        def recommendation_tool(applicant_json):
            """Get personalized recommendations for an applicant."""
            try:
                applicant_data = json.loads(applicant_json)
                recommendations = self.recommendation_system.get_recommendations(applicant_data)
                return recommendations
            except Exception as e:
                return f"Error generating recommendations: {str(e)}"
        
        tools = [
            Tool(
                name="PolicyQA",
                func=policy_qa_tool,
                description="Useful for answering questions about loan policies, eligibility criteria, required documents, interest rates, and other policy-related information. Input should be a specific question about loan policies."
            ),
            Tool(
                name="EligibilityCheck",
                func=eligibility_check_tool,
                description="Useful for checking if an applicant is eligible for a loan. Input should be a JSON string with applicant details: name, age, salary, loanAmount, creditScore, and optionally loanType (personal/home). Example: '{\"name\": \"John\", \"age\": 30, \"salary\": 60000, \"loanAmount\": 500000, \"creditScore\": 750, \"loanType\": \"personal\"}'"
            ),
            Tool(
                name="Recommendations",
                func=recommendation_tool,
                description="Useful for getting personalized recommendations for loan applicants. Input should be a JSON string with applicant details including eligibility status. Example: '{\"name\": \"John\", \"age\": 30, \"salary\": 60000, \"loanAmount\": 500000, \"creditScore\": 750, \"loanType\": \"personal\", \"eligible\": true}'"
            )
        ]
        
        return tools
    
    def _create_agent(self):
        """
        Create the ReAct agent with tools.
        """
        # Define the prompt template
        prompt_template = """You are a helpful Loan Eligibility Assistant at a bank. Your role is to help customers with loan-related queries.

You have access to the following tools:
{tools}

Tool names: {tool_names}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought: {agent_scratchpad}"""
        
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["input", "agent_scratchpad", "tools", "tool_names"]
        )
        
        # Create the agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create the agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=5
        )
        
        return agent_executor
    
    def query(self, user_query):
        """
        Process a user query through the agent.
        
        Args:
            user_query (str): The user's question or request
            
        Returns:
            str: The agent's response
        """
        try:
            response = self.agent.invoke({"input": user_query})
            return response['output']
        except Exception as e:
            return f"Error processing query: {str(e)}"
    
    def chat(self, user_query, applicant_context=None):
        """
        Chat with the agent with optional applicant context.
        
        Args:
            user_query (str): The user's question or request
            applicant_context (dict, optional): Applicant information for context
            
        Returns:
            str: The agent's response
        """
        if applicant_context:
            context_str = f"\n\nApplicant Context: {json.dumps(applicant_context)}"
            user_query = user_query + context_str
        
        return self.query(user_query)


# Test the loan agent
if __name__ == "__main__":
    print("Initializing Loan Agent...")
    agent = LoanAgent()
    
    print("\n" + "="*70)
    print("Testing Loan Agent with Sample Queries")
    print("="*70 + "\n")
    
    test_queries = [
        "What is the minimum salary required for a personal loan?",
        "Is a customer with salary ₹50,000 and credit score 720 eligible for a ₹4 lakh loan?",
        "What documents are required for a home loan?",
        "How can an applicant with credit score 650 improve their eligibility?"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"Query {i}: {query}")
        print("-" * 70)
        response = agent.query(query)
        print(response)
        print("\n" + "="*70 + "\n")
    
    # Test with applicant context
    print("Testing with Applicant Context")
    print("-" * 70)
    applicant_context = {
        "name": "John",
        "age": 30,
        "salary": 45000,
        "loanAmount": 400000,
        "creditScore": 680
    }
    
    context_query = "Can you help this applicant understand their loan options?"
    response = agent.chat(context_query, applicant_context)
    print(response)