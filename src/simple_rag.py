"""
Simple RAG System for Loan Policy Q&A
Simplified version compatible with newer LangChain versions
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

class SimpleRAG:
    def __init__(self, documents_path=None, create_vector_store=True):
        """
        Initialize the simple RAG system with loan policy documents.
        
        Args:
            documents_path (str): Path to the directory containing policy documents
            create_vector_store (bool): Whether to create vector store on initialization
        """
        # Set default documents path relative to project root
        if documents_path is None:
            # Get the directory containing this file (src/)
            current_dir = pathlib.Path(__file__).parent
            # Go up to project root and then to documents
            self.documents_path = str(current_dir.parent / "documents")
        else:
            self.documents_path = documents_path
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
        
        # Initialize embeddings (will fail if API doesn't support embeddings)
        try:
            self.embeddings = OpenAIEmbeddings(
                api_key=self.api_key,
                base_url=self.base_url
            )
            self.embeddings_available = True
        except Exception as e:
            print(f"Warning: Embeddings not available: {str(e)}")
            self.embeddings_available = False
            self.embeddings = None
        
        # Load and process documents (optional)
        self.vector_store = None
        self.documents = None
        if create_vector_store and self.embeddings_available:
            try:
                self.vector_store = self._create_vector_store()
            except Exception as e:
                print(f"Warning: Could not create vector store: {str(e)}")
                # Load documents anyway for fallback
                self.documents = self._load_documents()
        else:
            # Load documents for fallback keyword search
            self.documents = self._load_documents()
    
    def _load_documents(self):
        """Load all text documents from the documents directory."""
        documents = []
        doc_files = [
            "personal_loan_policy.txt",
            "home_loan_policy.txt", 
            "credit_score_guidelines.txt",
            "required_documents.txt"
        ]
        
        for doc_file in doc_files:
            file_path = os.path.join(self.documents_path, doc_file)
            if os.path.exists(file_path):
                try:
                    loader = TextLoader(file_path, encoding='utf-8')
                    documents.extend(loader.load())
                except:
                    try:
                        # Try with different encoding if utf-8 fails
                        loader = TextLoader(file_path, encoding='latin-1')
                        documents.extend(loader.load())
                    except Exception as e:
                        print(f"Warning: Could not load {file_path}: {str(e)}")
            else:
                print(f"Warning: {file_path} not found")
        
        return documents
    
    def _create_vector_store(self):
        """Create FAISS vector store from documents."""
        documents = self._load_documents()
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        print(f"Created {len(chunks)} document chunks")
        
        # Create FAISS vector store
        vector_store = FAISS.from_documents(chunks, self.embeddings)
        
        return vector_store
    
    def _keyword_search(self, question, k=3):
        """
        Simple keyword search fallback when vector store is not available.
        
        Args:
            question (str): The question to search for
            k (int): Number of relevant chunks to retrieve
            
        Returns:
            str: Combined text from relevant documents
        """
        if not self.documents:
            return "No documents available for search."
        
        # Extract keywords from question (simple approach)
        keywords = question.lower().split()
        keywords = [kw for kw in keywords if len(kw) > 3]  # Filter short words
        
        # Score documents based on keyword matches
        scored_docs = []
        for doc in self.documents:
            score = 0
            content_lower = doc.page_content.lower()
            for keyword in keywords:
                if keyword in content_lower:
                    score += content_lower.count(keyword)
            if score > 0:
                scored_docs.append((score, doc))
        
        # Sort by score and get top k
        scored_docs.sort(reverse=True, key=lambda x: x[0])
        top_docs = [doc for score, doc in scored_docs[:k]]
        
        if not top_docs:
            # Return all documents if no matches found
            top_docs = self.documents[:k]
        
        return "\n\n".join([doc.page_content for doc in top_docs])
    
    def query(self, question, k=3):
        """
        Query the RAG system with a question.
        
        Args:
            question (str): The question to ask
            k (int): Number of relevant chunks to retrieve
            
        Returns:
            str: The answer to the question
        """
        # Check if vector store is available
        relevant_docs = None
        if self.vector_store is not None:
            # Use vector store for semantic search
            relevant_docs = self.vector_store.similarity_search(question, k=k)
            context = "\n\n".join([doc.page_content for doc in relevant_docs])
        else:
            # Fallback to simple keyword search
            context = self._keyword_search(question, k=k)
            # Create mock documents for source tracking
            relevant_docs = self.documents[:k] if self.documents else []
        
        # Create system message
        system_message = """You are a helpful Loan Eligibility Assistant at a bank. 
Use the provided context to answer questions about loan policies, eligibility criteria, 
required documents, interest rates, and other policy-related information.

If you don't know the answer based on the context, say that you don't know. 
Don't make up information."""
        
        # Create user message with context and question
        user_message = f"""Context: {context}

Question: {question}

Please provide a helpful and accurate answer based on the context above."""
        
        # Get response from LLM
        messages = [
            SystemMessage(content=system_message),
            HumanMessage(content=user_message)
        ]
        
        response = self.llm.invoke(messages)
        
        # Add source information
        answer = response.content
        if relevant_docs:
            sources = [doc.metadata.get('source', 'Unknown') for doc in relevant_docs]
            unique_sources = list(set(sources))
            answer += f"\n\nSources: {', '.join(unique_sources)}"
        
        return answer
    
    def save_vector_store(self, path="../data/vector_store"):
        """Save the vector store to disk."""
        self.vector_store.save_local(path)
        print(f"Vector store saved to {path}")
    
    def load_vector_store(self, path="../data/vector_store"):
        """Load the vector store from disk."""
        self.vector_store = FAISS.load_local(
            path, 
            self.embeddings,
            allow_dangerous_deserialization=True
        )
        print(f"Vector store loaded from {path}")


# Test the simple RAG system
if __name__ == "__main__":
    print("Initializing Simple RAG System...")
    rag = SimpleRAG()
    
    # Save vector store for future use
    rag.save_vector_store()
    
    print("\n" + "="*50)
    print("Testing Simple RAG System with Sample Questions")
    print("="*50 + "\n")
    
    test_questions = [
        "What is the minimum salary required for a personal loan?",
        "What credit score is needed for a home loan?",
        "What documents are required for a loan application?",
        "What is the maximum loan amount for a personal loan?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"Question {i}: {question}")
        print("-" * 50)
        answer = rag.query(question)
        print(answer)
        print("\n" + "="*50 + "\n")