# 🚀 QUICK START GUIDE - LLM Security Helper

## ⚡ Installation (3 minutes)

### Step 1: Extract Files
Download zip or clone repo
### Step 2: Install Dependencies
Open terminal/command prompt in the folder and run:
```bash
pip install streamlit groq python-dotenv
```

Or use the requirements.txt:
```bash
pip install -r requirements.txt
```

### Step 3: Verify API Key
Your API key is already configured in the `.env` file:
```
GROQ_API_KEY=your api key
```

### Step 4: Run the App
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

---

## 🎯 How to Use for Your Demo

### Tab 1: Code Vulnerability Scanner

**What it does:** Analyzes code for security vulnerabilities like SQL injection, XSS, etc.

**Demo Steps:**
1. Click on **"Code Vulnerability Scanner"** tab
2. Select an example from the dropdown (e.g., "SQL Injection Example")
3. Click **"🔍 Analyze Code"**
4. Wait 3-5 seconds for AI analysis
5. Review the results:
   - Security Score (0-100)
   - Identified vulnerabilities with severity
   - Recommended fixes with secure code

**For Dynamic Input:**
- Paste the code given by your instructor
- Click "Analyze Code"
- Show the results

### Tab 2: GenAI Security Analyzer

**What it does:** Maps GenAI app vulnerabilities to OWASP LLM Top 10 and ATLAS framework

**Demo Steps:**
1. Click on **"GenAI Security Analyzer"** tab
2. Select an example (e.g., "RAG-based Customer Support Bot")
3. Click **"🛡️ Analyze Security"**
4. Wait 5-10 seconds for AI analysis
5. Review the results:
   - Critical risks
   - OWASP LLM vulnerabilities (LLM01-LLM10)
   - ATLAS threats
   - Security recommendations

**For Dynamic Input:**
- Paste the app specs given by your instructor
- Click "Analyze Security"
- Show the OWASP and ATLAS mappings

---

## 🔧 Configuration (Optional)

### Change Model
In the sidebar, you can select different models:
- **llama-3.3-70b-versatile** ← Recommended (best performance)
- llama-3.1-70b-versatile
- mixtral-8x7b-32768
- llama-3.1-8b-instant (fastest)

### Adjust Temperature
- **0.1** = More consistent, deterministic results
- **0.5** = Balanced
- **1.0** = More creative, varied responses

---

## 💡 Example Test Cases

### Tab 1 Examples Built-in:
1. **SQL Injection** - Vulnerable database query
2. **XSS** - Cross-site scripting vulnerability  
3. **Command Injection** - OS command execution flaw
4. **Insecure Deserialization** - Unsafe pickle usage

### Tab 2 Examples Built-in:
1. **RAG-based Customer Support Bot** - Shows OWASP LLM01, LLM03, LLM06
2. **Code Generation Assistant** - Shows LLM07, LLM09, ATLAS threats
3. **Autonomous AI Agent** - Shows multiple OWASP and ATLAS risks

---

## ❗ Troubleshooting

### "GROQ_API_KEY not found"
- Make sure `.env` file is in the same folder as `app.py`
- Check that `.env` contains: `GROQ_API_KEY=your api key`

### "No module named 'streamlit'"
Run: `pip install streamlit groq python-dotenv`

### App doesn't open in browser
Manually go to: `http://localhost:8501`

### Port already in use
Run: `streamlit run app.py --server.port 8502`

### API Rate Limit
Wait 1 minute and try again (free tier has rate limits)

---


### app demonstrates:
✅ Third-party LLM API integration (Groq)
✅ Part 1: Code vulnerability detection with security fixes
✅ Part 2: GenAI app analysis with OWASP & ATLAS mapping
✅ Clean, professional interface
✅ Works with dynamic input (paste any code/specs)
✅ Secure API key handling (environment variables)
✅ Real-time AI analysis
✅ Specific, actionable security recommendations

---

## 🎓 Demo Script for Class

**Introduction (10 seconds):**
"This is my LLM Security Helper - it uses Groq's Llama 3.3 model to detect security vulnerabilities in code and GenAI applications."

**Part 1 Demo (30 seconds):**
1. "Here's a vulnerable SQL query with string concatenation"
2. [Click Analyze]
3. "The AI detects SQL injection vulnerability, rates it as Critical severity"
4. "It provides a secure fix using parameterized queries"

**Part 2 Demo (30 seconds):**
1. "Here's a RAG-based customer support bot with database access"
2. [Click Analyze]
3. "The AI maps this to OWASP LLM03 (Training Data Poisoning) and LLM06 (Sensitive Information Disclosure)"
4. "It also identifies ATLAS threats like Model Evasion"
5. "Provides specific mitigations like input validation and access controls"

**Dynamic Input (if given):**
1. Paste instructor's code/specs
2. Click analyze
3. Show results


---


## 🔐 Security Features

✅ API key stored in `.env` file (not in code)
✅ `.gitignore` prevents committing secrets to Git
✅ Environment variables loaded securely
✅ No hardcoded credentials
✅ Safe for GitHub repository submission

---

## 🎉 You're Ready!

1. Run: `streamlit run app.py`
2. Test both tabs with examples
3. Practice your demo
4. You're good to go! 🚀

