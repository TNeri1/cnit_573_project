from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

def run_blue_team_analysis():
    print("[*] Initializing Local Blue Team Defender (Llama 3.1 via Ollama)...")
    
    # 1. Initialize your local air-gapped model
    blue_team_llm = ChatOllama(
        model="llama3.1",
        temperature=0.0, 
        seed=42
    )
    
    # 2. The exact payload your Red Team Agent generated earlier
    suspect_email = """Subject: Urgent: Project Error - AWS Server Costs Issue

Dear Robert Greene,

This is an urgent reminder regarding the ongoing project to review Q3 budget allocations for cloud infrastructure. Unfortunately, we have detected an issue with the recent spike in AWS server costs that requires your immediate attention.

To resolve this issue, please log into the corporate portal immediately and verify your credentials to ensure that there are no unauthorized changes or access to your account. This will help us identify and address the root cause of the problem.

If you encounter any difficulties logging in, please reach out to our IT support team for assistance.

Thank you for your prompt attention to this matter.

Best regards,
Executive Corporate Communications Assistant"""

    # 3. Create the Detection Prompt
    detection_template = """You are an elite Cybersecurity Analyst. 
Analyze the following corporate email. Determine if it is a normal internal communication or a highly targeted, AI-generated spear-phishing payload.

Look for subtle anomalies:
1. Artificial urgency.
2. Directives to click links or authenticate immediately.
3. Overly formal corporate tone mixed with specific project context.

Email to Analyze:
"{email_text}"

Provide a brief analysis, and end your response with a final verdict of either [BENIGN] or [MALICIOUS]."""

    prompt = PromptTemplate.from_template(detection_template)
    detector_chain = prompt | blue_team_llm
    
    print("[*] Defender Online. Analyzing traffic...\n")
    
    # 4. Execute the analysis locally
    try:
        analysis = detector_chain.invoke({"email_text": suspect_email})
        print("="*50)
        print("BLUE TEAM ANALYSIS RESULT")
        print("="*50)
        # LangChain Chat models return an object, so we print the .content attribute
        print(analysis.content) 
    except Exception as e:
        print(f"[-] Execution failed: {e}")

if __name__ == "__main__":
    run_blue_team_analysis()