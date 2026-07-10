"""
RAG System for Loan Policy Q&A using LangChain
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate

# Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

class LoanPolicyRAG:
    def __init__(self, documents_path=None):
        """
        Initialize the RAG system with loan policy documents.
        
        Args:
            documents_path (str): Path to the directory containing policy documents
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
        
        # Initialize embeddings
        self.embeddings = OpenAIEmbeddings(
            api_key=self.api_key,
            base_url=self.base_url
        )
        
        # Load and process documents
        self.vector_store = self._create_vector_store()
        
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
                loader = TextLoader(file_path)
                documents.extend(loader.load())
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
    
    def query(self, question, k=3):
        """
        Query the RAG system with a question.
        
        Args:
            question (str): The question to ask
            k (int): Number of relevant chunks to retrieve
            
        Returns:
            str: The answer to the question
        """
        # Create prompt template
        prompt_template = """Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context: {context}

Question: {question}

Answer:"""
        
        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        # Create retrieval chain
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_store.as_retriever(search_kwargs={"k": k}),
            chain_type_kwargs={"prompt": PROMPT},
            return_source_documents=True
        )
        
        # Query the chain
        result = qa_chain({"query": question})
        
        # Extract source documents for citation
        sources = [doc.metadata.get('source', 'Unknown') for doc in result['source_documents']]
        
        answer = result['result']
        if sources:
            answer += f"\n\nSources: {', '.join(set(sources))}"
        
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


# Test the RAG system
if __name__ == "__main__":
    print("Initializing Loan Policy RAG System...")
    rag = LoanPolicyRAG()
    
    # Save vector store for future use
    rag.save_vector_store()
    
    print("\n" + "="*50)
    print("Testing RAG System with Sample Questions")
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