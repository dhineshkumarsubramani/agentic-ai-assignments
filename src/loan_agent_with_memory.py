"""
LangChain Agent for Loan Eligibility Assistant with Conversation Memory
Combines RAG, Eligibility Checker, and Recommendation System with Memory
"""

import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.memory import ConversationBufferMemory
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

class LoanAgentWithMemory:
    def __init__(self):
        """
        Initialize the loan agent with all tools and conversation memory.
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
        
        # Initialize conversation memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            input_key="input",
            output_key="output"
        )
        
        # Store applicant context
        self.applicant_context = {}
        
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
                
                # Store applicant context
                self.applicant_context.update(applicant_data)
                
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
                
                # Merge with stored context
                applicant_data = {**self.applicant_context, **applicant_data}
                
                recommendations = self.recommendation_system.get_recommendations(applicant_data)
                return recommendations
            except Exception as e:
                return f"Error generating recommendations: {str(e)}"
        
        def get_applicant_context_tool(input_str):
            """Get the current applicant context from memory."""
            if self.applicant_context:
                return json.dumps(self.applicant_context, indent=2)
            else:
                return "No applicant information stored in memory yet."
        
        def update_applicant_context_tool(context_json):
            """Update applicant context with new information."""
            try:
                new_context = json.loads(context_json)
                self.applicant_context.update(new_context)
                return f"Applicant context updated: {json.dumps(self.applicant_context, indent=2)}"
            except Exception as e:
                return f"Error updating context: {str(e)}"
        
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
            ),
            Tool(
                name="GetApplicantContext",
                func=get_applicant_context_tool,
                description="Useful for retrieving the current applicant information stored in memory. No input required."
            ),
            Tool(
                name="UpdateApplicantContext",
                func=update_applicant_context_tool,
                description="Useful for updating applicant information in memory. Input should be a JSON string with the fields to update. Example: '{\"salary\": 70000, \"creditScore\": 780}'"
            )
        ]
        
        return tools
    
    def _create_agent(self):
        """
        Create the ReAct agent with tools and memory.
        """
        # Define the prompt template with memory
        prompt_template = """You are a helpful Loan Eligibility Assistant at a bank with excellent memory. Your role is to help customers with loan-related queries and remember their information throughout the conversation.

You have access to the following tools:
{tools}

Tool names: {tool_names}

You have access to conversation history and applicant context. Use this information to provide personalized responses.

Previous conversation:
{chat_history}

Current applicant context (if available):
Note: If the user has shared personal information like name, age, salary, or credit score in previous messages, remember it for future questions.

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do and check if relevant information is in memory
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
            input_variables=["input", "agent_scratchpad", "tools", "tool_names", "chat_history"]
        )
        
        # Create the agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create the agent executor with memory
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=5
        )
        
        return agent_executor
    
    def query(self, user_query):
        """
        Process a user query through the agent with memory.
        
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
    
    def chat(self, user_query):
        """
        Chat with the agent with automatic memory management.
        
        Args:
            user_query (str): The user's question or request
            
        Returns:
            str: The agent's response
        """
        return self.query(user_query)
    
    def get_conversation_history(self):
        """
        Get the conversation history.
        
        Returns:
            list: List of messages in the conversation
        """
        return self.memory.chat_memory.messages
    
    def get_applicant_context(self):
        """
        Get the current applicant context.
        
        Returns:
            dict: Applicant information stored in memory
        """
        return self.applicant_context
    
    def clear_memory(self):
        """Clear the conversation memory and applicant context."""
        self.memory.clear()
        self.applicant_context = {}
        return "Memory cleared successfully."
    
    def set_applicant_context(self, context):
        """
        Set the applicant context directly.
        
        Args:
            context (dict): Applicant information to store
        """
        self.applicant_context.update(context)
        return f"Applicant context set: {json.dumps(self.applicant_context, indent=2)}"


# Test the loan agent with memory
if __name__ == "__main__":
    print("Initializing Loan Agent with Memory...")
    agent = LoanAgentWithMemory()
    
    print("\n" + "="*70)
    print("Testing Loan Agent with Memory - Multi-turn Conversation")
    print("="*70 + "\n")
    
    # Simulate a conversation
    conversation = [
        "Hi, I'm John and I want to apply for a personal loan.",
        "I'm 30 years old and my monthly salary is ₹60,000.",
        "My credit score is 750 and I want to borrow ₹5 lakhs.",
        "Am I eligible for this loan?",
        "What documents do I need to submit?",
        "Can you give me some recommendations to get better interest rates?"
    ]
    
    for i, query in enumerate(conversation, 1):
        print(f"Turn {i}: {query}")
        print("-" * 70)
        response = agent.chat(query)
        print(response)
        
        # Show memory state
        context = agent.get_applicant_context()
        if context:
            print(f"\n[Applicant Context in Memory: {json.dumps(context, indent=2)}]")
        
        print("\n" + "="*70 + "\n")
    
    # Test memory retrieval
    print("Final Applicant Context in Memory:")
    print(json.dumps(agent.get_applicant_context(), indent=2))
    
    print("\nConversation Summary:")
    for msg in agent.get_conversation_history():
        print(f"{type(msg).__name__}: {msg.content[:100]}...")