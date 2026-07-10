# API Key Usage Locations - Loan Eligibility Assistant

## 🔑 API Key Configuration and Usage

### **Location 1: Environment Configuration File**

**File**: `C:\Users\Administrator\agentic-ai-2026\config\.env`

This is where the API key is stored:
```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

**Purpose**: Secure storage of the API key outside the source code

---

### **Location 2: Source Code Files (5 files)**

All Python source files load the API key from environment variables using this pattern:

#### **Pattern Used in All Source Files**:
```python
# Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

class ClassName:
    def __init__(self):
        # Get API key from environment
        self.api_key = os.environ.get("ANTHROPIC_API_KEY")
        self.base_url = "https://llmgwext-wp.tekstac.com/v1"
        
        # Validate API key exists
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        
        # Use API key in LLM initialization
        self.llm = ChatOpenAI(
            model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
            temperature=0.3,
            max_tokens=1024,
            api_key=self.api_key,  # <-- API KEY USED HERE
            base_url=self.base_url
        )
```

#### **Specific File Locations**:

**1. `src/rag_system.py` (Lines 15-19)**
```python
# Lines 15-19: Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

# Line 27: Get API key
self.api_key = os.environ.get("ANTHROPIC_API_KEY")

# Line 30-31: Validate API key
if not self.api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

# Line 38: Use in LLM initialization
self.llm = ChatOpenAI(
    api_key=self.api_key,  # <-- USED HERE
    base_url=self.base_url
)

# Line 44: Use in embeddings initialization
self.embeddings = OpenAIEmbeddings(
    api_key=self.api_key,  # <-- USED HERE
    base_url=self.base_url
)
```

**2. `src/eligibility_checker.py` (Lines 11-16)**
```python
# Lines 11-16: Load environment variables
import pathlib
# Get the absolute path of the current file, go up to project root
current_file_path = pathlib.Path(__file__).resolve()
project_root = current_file_path.parent.parent.parent
env_path = project_root / "config" / ".env"
load_dotenv(dotenv_path=str(env_path), override=True)

# Line 19: Get API key
self.api_key = os.environ.get("ANTHROPIC_API_KEY")

# Line 22-23: Validate API key
if not self.api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

# Line 30: Use in LLM initialization
self.llm = ChatOpenAI(
    api_key=self.api_key,  # <-- USED HERE
    base_url=self.base_url
)
```

**3. `src/recommendation_system.py` (Lines 12, 19, 23, 30)**
```python
# Line 12: Load environment variables
load_dotenv(dotenv_path="../claudeapitest/.env", override=True)

# Line 19: Get API key
self.api_key = os.environ.get("ANTHROPIC_API_KEY")

# Line 22-23: Validate API key
if not self.api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

# Line 30: Use in LLM initialization
self.llm = ChatOpenAI(
    api_key=self.api_key,  # <-- USED HERE
    base_url=self.base_url
)
```

**4. `src/loan_agent.py` (Lines 12, 25, 29, 36)**
```python
# Line 12: Load environment variables
load_dotenv(dotenv_path="../claudeapitest/.env", override=True)

# Line 25: Get API key
self.api_key = os.environ.get("ANTHROPIC_API_KEY")

# Line 28-29: Validate API key
if not self.api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

# Line 36: Use in LLM initialization
self.llm = ChatOpenAI(
    api_key=self.api_key,  # <-- USED HERE
    base_url=self.base_url
)
```

**5. `src/loan_agent_with_memory.py` (Lines 12, 26, 30, 37)**
```python
# Line 12: Load environment variables
load_dotenv(dotenv_path="../claudeapitest/.env", override=True)

# Line 26: Get API key
self.api_key = os.environ.get("ANTHROPIC_API_KEY")

# Line 29-30: Validate API key
if not self.api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

# Line 37: Use in LLM initialization
self.llm = ChatOpenAI(
    api_key=self.api_key,  # <-- USED HERE
    base_url=self.base_url
)
```

---

### **Location 3: Documentation Files (References only)**

The following documentation files mention the API key for setup instructions:

- **README.md** (Lines 94, 126, 243) - Setup instructions
- **QUICK_START.md** (Lines 14, 78) - Quick setup guide
- **HOW_TO_USE.md** (Lines 13, 31, 433) - User manual
- **PROJECT_SUMMARY.md** (Line 111) - Project summary
- **demo.py** (Line 168) - Demo script

These are **documentation references only** - the API key is not actually used in these files.

---

## 🔍 How the API Key Flow Works

### **Step-by-Step Flow**:

1. **Storage**: API key stored in `claudeapitest/.env`
   ```
   ANTHROPIC_API_KEY=your_actual_api_key_here
   ```

2. **Loading**: Each Python file loads environment variables
   ```python
   load_dotenv(dotenv_path="../claudeapitest/.env", override=True)
   ```

3. **Retrieval**: API key retrieved from environment
   ```python
   self.api_key = os.environ.get("ANTHROPIC_API_KEY")
   ```

4. **Validation**: Check if API key exists
   ```python
   if not self.api_key:
       raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
   ```

5. **Usage**: API key passed to LLM and embeddings
   ```python
   ChatOpenAI(api_key=self.api_key, base_url=self.base_url)
   OpenAIEmbeddings(api_key=self.api_key, base_url=self.base_url)
   ```

---

## 🛡️ Security Architecture

### **Security Best Practices Implemented**:

1. **Environment Variables**: API key stored in `.env` file, not hardcoded
2. **Centralized Location**: Single source of truth in `claudeapitest/.env`
3. **Validation**: Each component validates API key existence before use
4. **Error Handling**: Clear error messages if API key is missing
5. **Override Protection**: Uses `override=True` to ensure fresh loading

### **Files That DO NOT Contain API Keys**:
- ✅ All Python source files (no hardcoded keys)
- ✅ Documentation files (references only)
- ✅ Configuration files (no sensitive data)
- ✅ Policy documents (business rules only)

---

## 🔧 Configuration Summary

### **API Configuration Parameters**:

**API Key Source**: Environment variable `ANTHROPIC_API_KEY`
**Config File**: `config/.env`
**Base URL**: `https://llmgwext-wp.tekstac.com/v1`
**Model**: `global.anthropic.claude-haiku-4-5-20251001-v1:0`

### **Components Using API Key**:

1. **ChatOpenAI LLM** - For generating responses
2. **OpenAIEmbeddings** - For creating document embeddings
3. **All 5 System Components**:
   - RAG System
   - Eligibility Checker
   - Recommendation System
   - Loan Agent
   - Loan Agent with Memory

---

## 📝 How to Change API Key

### **If You Need to Update the API Key**:

1. **Edit the .env file**:
   ```bash
   # Navigate to the directory
   cd C:\Users\Administrator\agentic-ai-2026\claudeapitest
   
   # Edit .env file
   notepad .env
   
   # Update the line:
   ANTHROPIC_API_KEY=new_api_key_here
   ```

2. **No Code Changes Required**: All source files automatically load from environment

3. **Restart Applications**: Restart any running Python scripts or Streamlit app

---

## 🚨 Troubleshooting API Key Issues

### **Common Error Messages**:

**Error**: `ANTHROPIC_API_KEY not found in environment variables`

**Solution**:
1. Check if `.env` file exists in `claudeapitest/` directory
2. Verify the API key is set correctly in `.env`
3. Ensure no extra spaces around the API key
4. Check file path in `load_dotenv()` is correct

**Error**: `Invalid API key`

**Solution**:
1. Verify the API key is correct
2. Check if the API key has expired
3. Ensure you're using the correct API endpoint

**Error**: `ModuleNotFoundError: No module named 'dotenv'`

**Solution**:
```bash
pip install python-dotenv
```

---

## 📊 API Key Usage Summary

| Component | File | Lines Using API Key | Purpose |
|-----------|------|-------------------|---------|
| RAG System | `src/rag_system.py` | 15-19, 27, 31, 38, 44 | LLM + Embeddings |
| Eligibility Checker | `src/eligibility_checker.py` | 11-16, 19, 23, 30 | LLM |
| Recommendation System | `src/recommendation_system.py` | 10-15, 19, 23, 30 | LLM |
| Loan Agent | `src/loan_agent.py` | 17-22, 25, 29, 36 | LLM |
| Loan Agent with Memory | `src/loan_agent_with_memory.py` | 18-23, 26, 30, 37 | LLM |
| Simple RAG | `src/simple_rag.py` | 15-20, 27, 31, 38, 44 | LLM + Embeddings |
| Simple Agent | `src/loan_agent_simple.py` | 16-21, 27, 31, 38, 44 | LLM |
| Configuration | `config/.env` | 1 | API Key Storage |

---

## 🔐 Security Notes

- ✅ **No hardcoded API keys** in source code
- ✅ **Single source of truth** in environment file
- ✅ **Validation** before API calls
- ✅ **Clear error messages** for debugging
- ✅ **Standard Python security practices** followed

---

This documentation shows exactly where and how the API key is used throughout the Loan Eligibility Assistant project. The architecture follows security best practices by using environment variables and avoiding hardcoded credentials.