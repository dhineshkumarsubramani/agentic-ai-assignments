# Quick Start Guide - Loan Eligibility Assistant

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies (2 minutes)
```bash
cd loan-eligibility-assistant
pip install -r requirements.txt
```

### Step 2: Configure API Key (1 minute)
The API key is configured in `../config/.env` file:
```
ANTHROPIC_API_KEY=your_api_key_here
```

### Step 3: Run Demo (1 minute)
```bash
python demo.py
```

### Step 4: Launch Application (1 minute)
```bash
streamlit run app.py
```

Open browser at `http://localhost:8501`

---

## 🎯 3 Common Use Cases

### Use Case 1: Check Your Eligibility
1. Open the app
2. Go to "Eligibility Checker"
3. Enter your details:
   - Name, Age, Salary, Loan Amount, Credit Score
4. Click "Check Eligibility"
5. Get instant results!

### Use Case 2: Get Policy Information
1. Go to "Policy Q&A"
2. Ask: "What documents do I need for a home loan?"
3. Get instant answer with sources

### Use Case 3: Improve Your Chances
1. Complete eligibility check first
2. Go to "Recommendations"
3. Click "Generate Recommendations"
4. Follow personalized improvement steps

---

## 📋 Minimum Requirements

**System**:
- Python 3.8+
- 4GB RAM
- Internet connection

**Information Needed**:
- Age
- Monthly salary
- Desired loan amount
- Credit score (if known)

---

## 🆘 Quick Troubleshooting

**Problem**: "Module not found"
```bash
pip install -r requirements.txt
```

**Problem**: "API key not found"
- Check `../config/.env` file exists
- Verify ANTHROPIC_API_KEY is set in the config file

**Problem**: App won't open
```bash
streamlit cache clear
streamlit run app.py
```

---

## 📞 Need More Help?

- **Full User Guide**: See `HOW_TO_USE.md`
- **Showcase Guide**: See `SHOWCASE_GUIDE.md`
- **Technical Details**: See `README.md`
- **Run Demo**: `python demo.py`

---

## ✅ Success Checklist

Before starting, ensure:
- [ ] Python 3.8+ installed
- [ ] Internet connection available
- [ ] API key obtained
- [ ] 10 minutes available for setup

**You're ready to go! 🎉**