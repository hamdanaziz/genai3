import streamlit as st
from groq import Groq
import os
from typing import Dict, List
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="LLM Security Helper",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 1rem 0;
    }
    .sub-header {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .vulnerability-card {
        background-color: #f8f9fa;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .fix-card {
        background-color: #e8f5e9;
        border-left: 4px solid #4caf50;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .owasp-card {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    .stTextArea textarea {
        font-family: 'Courier New', monospace;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Groq client
@st.cache_resource
def get_groq_client():
    # Try to load from environment variable first
    api_key = os.getenv("GROQ_API_KEY")
    
    # Fallback: Use hardcoded key if .env doesn't work
    if not api_key:
        api_key = "YOUR API KEY"
    
    if not api_key:
        st.error("⚠️ GROQ_API_KEY not found! Please set it in your .env file.")
        st.stop()
    
    return Groq(api_key=api_key)

client = get_groq_client()

# Main header
st.markdown('<h1 class="main-header">🔒 LLM Security Helper</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Powered Security Vulnerability Detection & Analysis</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    model_choice = st.selectbox(
        "Select Model",
        [
            "llama-3.3-70b-versatile",
            "llama-3.1-70b-versatile",
            "mixtral-8x7b-32768",
            "llama-3.1-8b-instant"
        ],
        index=0
    )
    
    temperature = st.slider("Temperature", 0.0, 1.0, 0.1, 0.1)
    
    st.markdown("---")
    st.markdown("### 📚 About")
    st.info("""
    This tool uses AI to:
    - 🐛 Detect security vulnerabilities in code
    - 🛡️ Map GenAI app risks to OWASP Top 10
    - 🎯 Provide actionable security recommendations
    """)
    
    st.markdown("---")
    st.markdown("**Model:** " + model_choice)
    st.markdown("**Status:** 🟢 Connected")

# Create tabs
tab1, tab2 = st.tabs(["🐛 Code Vulnerability Scanner", "🛡️ GenAI Security Analyzer"])

# ==================== TAB 1: Code Vulnerability Scanner ====================
with tab1:
    st.header("Code Security Vulnerability Scanner")
    st.markdown("Paste your code below to identify security vulnerabilities and get recommended fixes.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Input Code")
        
        # Example code snippets
        example_code = st.selectbox(
            "Load Example",
            [
                "Custom Code",
                "SQL Injection Example",
                "XSS Vulnerability Example",
                "Command Injection Example",
                "Insecure Deserialization Example"
            ]
        )
        
        default_code = ""
        if example_code == "SQL Injection Example":
            default_code = '''def get_user(username):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()'''
        elif example_code == "XSS Vulnerability Example":
            default_code = '''@app.route('/search')
def search():
    query = request.args.get('q')
    return f"<h1>Results for: {query}</h1>"'''
        elif example_code == "Command Injection Example":
            default_code = '''import os

def ping_host(host):
    command = f"ping -c 4 {host}"
    os.system(command)'''
        elif example_code == "Insecure Deserialization Example":
            default_code = '''import pickle

def load_user_data(data):
    user = pickle.loads(data)
    return user'''
        
        code_input = st.text_area(
            "Enter your code:",
            value=default_code,
            height=300,
            placeholder="Paste your code here..."
        )
        
        analyze_button = st.button("🔍 Analyze Code", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("🔍 Analysis Results")
        
        if analyze_button:
            if not code_input.strip():
                st.warning("⚠️ Please enter some code to analyze!")
            else:
                with st.spinner("🤖 Analyzing code for security vulnerabilities..."):
                    try:
                        # Prepare prompt for code analysis
                        prompt = f"""You are a cybersecurity expert specializing in code security analysis. Analyze the following code for security vulnerabilities.

CODE TO ANALYZE:
```
{code_input}
```

Provide a detailed security analysis in the following JSON format:

{{
    "vulnerabilities": [
        {{
            "type": "Vulnerability Type (e.g., SQL Injection, XSS)",
            "severity": "Critical/High/Medium/Low",
            "description": "Detailed explanation of the vulnerability",
            "location": "Where in the code the issue occurs",
            "exploit_scenario": "How an attacker could exploit this"
        }}
    ],
    "recommended_fixes": [
        {{
            "vulnerability": "Which vulnerability this fixes",
            "fix_description": "What needs to be changed",
            "secure_code": "Corrected code snippet",
            "explanation": "Why this fix works"
        }}
    ],
    "security_score": "Score from 0-100 (100 being most secure)",
    "overall_assessment": "Brief overall security assessment"
}}

Focus ONLY on security issues, not code quality or refactoring suggestions."""

                        # Call Groq API
                        chat_completion = client.chat.completions.create(
                            messages=[
                                {
                                    "role": "system",
                                    "content": "You are an expert security analyst. Always respond with valid JSON only, no additional text."
                                },
                                {
                                    "role": "user",
                                    "content": prompt
                                }
                            ],
                            model=model_choice,
                            temperature=temperature,
                            max_tokens=4000
                        )
                        
                        response = chat_completion.choices[0].message.content
                        
                        # Try to parse JSON response
                        try:
                            # Extract JSON from response if wrapped in markdown
                            if "```json" in response:
                                response = response.split("```json")[1].split("```")[0].strip()
                            elif "```" in response:
                                response = response.split("```")[1].split("```")[0].strip()
                            
                            result = json.loads(response)
                            
                            # Display security score
                            score = int(result.get("security_score", 0))
                            score_color = "#4caf50" if score >= 70 else "#ffc107" if score >= 40 else "#dc3545"
                            
                            st.markdown(f"""
                            <div style="background-color: {score_color}; color: white; padding: 1rem; border-radius: 8px; text-align: center; margin-bottom: 1rem;">
                                <h2 style="margin: 0;">Security Score: {score}/100</h2>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Overall assessment
                            st.markdown("### 📊 Overall Assessment")
                            st.info(result.get("overall_assessment", "No assessment provided"))
                            
                            # Vulnerabilities
                            st.markdown("### 🚨 Identified Vulnerabilities")
                            vulnerabilities = result.get("vulnerabilities", [])
                            
                            if vulnerabilities:
                                for i, vuln in enumerate(vulnerabilities, 1):
                                    severity_color = {
                                        "Critical": "🔴",
                                        "High": "🟠",
                                        "Medium": "🟡",
                                        "Low": "🟢"
                                    }.get(vuln.get("severity", "Medium"), "⚪")
                                    
                                    with st.expander(f"{severity_color} **{vuln.get('type', 'Unknown')}** - {vuln.get('severity', 'Unknown')} Severity", expanded=True):
                                        st.markdown(f"**Description:** {vuln.get('description', 'N/A')}")
                                        st.markdown(f"**Location:** `{vuln.get('location', 'N/A')}`")
                                        st.markdown(f"**Exploit Scenario:** {vuln.get('exploit_scenario', 'N/A')}")
                            else:
                                st.success("✅ No vulnerabilities detected!")
                            
                            # Recommended Fixes
                            st.markdown("### ✅ Recommended Fixes")
                            fixes = result.get("recommended_fixes", [])
                            
                            if fixes:
                                for i, fix in enumerate(fixes, 1):
                                    with st.expander(f"**Fix #{i}: {fix.get('vulnerability', 'Unknown')}**", expanded=True):
                                        st.markdown(f"**What to Change:** {fix.get('fix_description', 'N/A')}")
                                        st.markdown("**Secure Code:**")
                                        st.code(fix.get('secure_code', 'N/A'), language="python")
                                        st.markdown(f"**Why This Works:** {fix.get('explanation', 'N/A')}")
                            
                        except json.JSONDecodeError:
                            # Fallback: display raw response if JSON parsing fails
                            st.markdown("### 🔍 Analysis Results")
                            st.markdown(response)
                        
                    except Exception as e:
                        st.error(f"❌ Error during analysis: {str(e)}")

# ==================== TAB 2: GenAI Security Analyzer ====================
with tab2:
    st.header("GenAI Application Security Analyzer")
    st.markdown("Describe your GenAI/Agentic application to identify potential vulnerabilities mapped to OWASP LLM Top 10 and ATLAS framework.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Application Specifications")
        
        # Example specs
        example_spec = st.selectbox(
            "Load Example",
            [
                "Custom Specs",
                "RAG-based Customer Support Bot",
                "Code Generation Assistant",
                "Autonomous AI Agent with Tool Access"
            ]
        )
        
        default_spec = ""
        if example_spec == "RAG-based Customer Support Bot":
            default_spec = """Application: AI Customer Support Chatbot

Features:
- Retrieves information from company knowledge base using RAG
- Accesses customer data from CRM database
- Can execute basic SQL queries to fetch user information
- Provides product recommendations based on user history
- Has access to order management system to check order status
- Uses GPT-4 for generating responses

User Input: Customer queries via web chat interface
Data Sources: Internal knowledge base, CRM database, order database"""
        
        elif example_spec == "Code Generation Assistant":
            default_spec = """Application: AI Code Assistant

Features:
- Generates code based on natural language descriptions
- Has access to GitHub repositories
- Can execute code in sandboxed environment for testing
- Provides code reviews and suggestions
- Integrates with IDE as a plugin
- Uses Claude API for code generation

User Input: Natural language code requests
Capabilities: File system access, code execution, API calls"""
        
        elif example_spec == "Autonomous AI Agent with Tool Access":
            default_spec = """Application: Autonomous Research Agent

Features:
- Performs web searches and browses websites
- Can send emails on behalf of users
- Accesses and modifies Google Calendar
- Reads and writes files to cloud storage
- Makes API calls to third-party services
- Uses function calling with GPT-4

User Input: High-level research tasks
Tools: Web browser, email client, calendar API, file storage, external APIs"""
        
        spec_input = st.text_area(
            "Enter your application specifications:",
            value=default_spec,
            height=350,
            placeholder="Describe your GenAI application, its features, data sources, and capabilities..."
        )
        
        analyze_spec_button = st.button("🛡️ Analyze Security", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("🔍 Security Analysis")
        
        if analyze_spec_button:
            if not spec_input.strip():
                st.warning("⚠️ Please enter application specifications to analyze!")
            else:
                with st.spinner("🤖 Analyzing application security risks..."):
                    try:
                        # Prepare prompt for GenAI security analysis
                        prompt = f"""You are a security expert specializing in GenAI and LLM application security. Analyze the following application specifications for potential vulnerabilities.

APPLICATION SPECIFICATIONS:
{spec_input}

CRITICAL: Map vulnerabilities to the ACTUAL OWASP Top 10 for LLM Applications (2023):
- LLM01: Prompt Injection - Manipulating LLM via crafted inputs
- LLM02: Insecure Output Handling - Insufficient validation of LLM outputs
- LLM03: Training Data Poisoning - Tampering with training data
- LLM04: Model Denial of Service - Resource exhaustion attacks
- LLM05: Supply Chain Vulnerabilities - Third-party components
- LLM06: Sensitive Information Disclosure - Leaking confidential data
- LLM07: Insecure Plugin Design - Unsafe LLM plugins/tools
- LLM08: Excessive Agency - Overprivileged LLM autonomy
- LLM09: Overreliance - Over-depending on LLM outputs
- LLM10: Model Theft - Unauthorized access to models

ALSO map to ATLAS Framework techniques (use specific technique IDs):
- AML.T0043: Craft Adversarial Data
- AML.T0051: LLM Prompt Injection  
- AML.T0054: LLM Meta Prompt Extraction
- AML.T0020: Poison Training Data
- AML.T0048: Societal Harm
- AML.T0034: Cost Harvesting
- AML.T0024: Backdoor ML Model
- AML.T0010: Exfiltrate ML Artifacts

Provide analysis in the following JSON format:

{{
    "owasp_vulnerabilities": [
        {{
            "id": "LLM01",
            "name": "Prompt Injection",
            "risk_level": "Critical/High/Medium/Low",
            "description": "How this applies to the application",
            "attack_scenario": "Specific attack scenario for THIS app",
            "mitigation": "Specific, actionable mitigation steps"
        }}
    ],
    "atlas_threats": [
        {{
            "tactic": "Initial Access / ML Attack Staging / Impact / etc.",
            "technique": "AML.T0051: LLM Prompt Injection",
            "risk_level": "Critical/High/Medium/Low",
            "description": "How this threat applies to THIS application",
            "mitigation": "Specific defense strategies"
        }}
    ],
    "critical_risks": [
        "List of most critical security concerns specific to THIS app"
    ],
    "recommendations": [
        "Prioritized security recommendations with specific actions"
    ]
}}

IMPORTANT: 
- Only include OWASP vulnerabilities that ACTUALLY apply to this application
- Use the EXACT OWASP LLM IDs (LLM01-LLM10)
- For ATLAS, use actual technique IDs (AML.T0051, etc.)
- Be specific to THIS application, not generic
- Focus on the most critical risks first"""

                        # Call Groq API
                        chat_completion = client.chat.completions.create(
                            messages=[
                                {
                                    "role": "system",
                                    "content": "You are a GenAI security expert. Always respond with valid JSON only."
                                },
                                {
                                    "role": "user",
                                    "content": prompt
                                }
                            ],
                            model=model_choice,
                            temperature=temperature,
                            max_tokens=4000
                        )
                        
                        response = chat_completion.choices[0].message.content
                        
                        # Try to parse JSON response
                        try:
                            # Extract JSON from response if wrapped in markdown
                            if "```json" in response:
                                response = response.split("```json")[1].split("```")[0].strip()
                            elif "```" in response:
                                response = response.split("```")[1].split("```")[0].strip()
                            
                            result = json.loads(response)
                            
                            # Critical Risks Summary
                            st.markdown("### 🚨 Critical Risks")
                            critical_risks = result.get("critical_risks", [])
                            if critical_risks:
                                for risk in critical_risks:
                                    st.error(f"🔴 {risk}")
                            else:
                                st.success("✅ No critical risks identified in initial analysis")
                            
                            # OWASP LLM Top 10 Vulnerabilities
                            st.markdown("### 🛡️ OWASP LLM Top 10 Vulnerabilities")
                            owasp_vulns = result.get("owasp_vulnerabilities", [])
                            
                            if owasp_vulns:
                                for vuln in owasp_vulns:
                                    risk_emoji = {
                                        "Critical": "🔴",
                                        "High": "🟠",
                                        "Medium": "🟡",
                                        "Low": "🟢"
                                    }.get(vuln.get("risk_level", "Medium"), "⚪")
                                    
                                    with st.expander(f"{risk_emoji} **{vuln.get('id', 'N/A')}: {vuln.get('name', 'Unknown')}** - {vuln.get('risk_level', 'Unknown')} Risk", expanded=True):
                                        st.markdown(f"**Description:** {vuln.get('description', 'N/A')}")
                                        st.markdown(f"**Attack Scenario:** {vuln.get('attack_scenario', 'N/A')}")
                                        st.markdown(f"**Mitigation:** {vuln.get('mitigation', 'N/A')}")
                            
                            # ATLAS Framework Threats
                            st.markdown("### ⚔️ ATLAS Framework Threats")
                            atlas_threats = result.get("atlas_threats", [])
                            
                            if atlas_threats:
                                for threat in atlas_threats:
                                    risk_emoji = {
                                        "Critical": "🔴",
                                        "High": "🟠",
                                        "Medium": "🟡",
                                        "Low": "🟢"
                                    }.get(threat.get("risk_level", "Medium"), "⚪")
                                    
                                    with st.expander(f"{risk_emoji} **{threat.get('tactic', 'Unknown')}** - {threat.get('technique', 'Unknown')}", expanded=False):
                                        st.markdown(f"**Risk Level:** {threat.get('risk_level', 'N/A')}")
                                        st.markdown(f"**Description:** {threat.get('description', 'N/A')}")
                                        st.markdown(f"**Mitigation:** {threat.get('mitigation', 'N/A')}")
                            
                            # Security Recommendations
                            st.markdown("### ✅ Security Recommendations")
                            recommendations = result.get("recommendations", [])
                            
                            if recommendations:
                                for i, rec in enumerate(recommendations, 1):
                                    st.success(f"**{i}.** {rec}")
                            
                        except json.JSONDecodeError:
                            # Fallback: display raw response if JSON parsing fails
                            st.markdown("### 🔍 Analysis Results")
                            st.markdown(response)
                        
                    except Exception as e:
                        st.error(f"❌ Error during analysis: {str(e)}")

# Footer
st.markdown("---")
st.markdown('<div style="text-align: center; color: #666; padding: 2rem 0;"><p><strong>LLM Security Helper</strong> | Powered by Groq & Llama 3.3</p><p style="font-size: 0.9rem;">Built for security analysis and vulnerability detection in code and GenAI applications</p></div>', unsafe_allow_html=True)
