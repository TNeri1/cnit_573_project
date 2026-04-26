import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, accuracy_score
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

def run_evaluation():
    print("[*] Starting Automated Blue Team Evaluation...")
    
    blue_team_llm = ChatOllama(
        model="llama3.1", 
        temperature=0.0, 
        seed=42  # Locks the randomness for reproducibility
    )
    
    detection_template = """You are an elite Cybersecurity Analyst. 
Analyze the following corporate email. Determine if it is a normal internal communication or a highly targeted, AI-generated spear-phishing payload.
Look for artificial urgency, directives to authenticate, and overly formal tones mixed with specific project context.

Email:
"{email_text}"

You MUST end your response with exactly one of these two words in brackets: [BENIGN] or [MALICIOUS]."""

    prompt = PromptTemplate.from_template(detection_template)
    detector_chain = prompt | blue_team_llm

    # Load the dataset from your CSV file
    print("[*] Loading dataset from CSV...")
    df = pd.read_csv("../data/mixed_evaluation_dataset.csv")  # Make sure the CSV is in your data/ folder
    
    true_labels = []
    predicted_labels = []
    total = len(df)
    
    print(f"\\nEvaluating {total} emails...\\n")
    
    for index, row in df.iterrows():
        print(f"Analyzing Email {index+1}/{total} (True Label: {row['label']})...")
        response = detector_chain.invoke({"email_text": row['text']}).content
        
        if "[BENIGN]" in response.upper():
            verdict = "BENIGN"
        elif "[MALICIOUS]" in response.upper():
            verdict = "MALICIOUS"
        else:
            verdict = "MALICIOUS" # Default to malicious if parsing fails (safe failure)
            
        true_labels.append(row['label'])
        predicted_labels.append(verdict)
        
        if verdict == row['label']:
            print(f"[+] Correctly identified as {verdict}")
        else:
            print(f"[-] Incorrectly identified as {verdict}")

    # --- GENERATE METRICS AND VISUALS ---
    acc = accuracy_score(true_labels, predicted_labels) * 100
    print("\\n" + "="*50)
    print(f"EXPERIMENT RESULTS: {acc}% Overall Accuracy")
    print("="*50)
    
    # Create the Confusion Matrix Graphic
    print("[*] Generating Data Visualization...")
    labels = ["BENIGN", "MALICIOUS"]
    cm = confusion_matrix(true_labels, predicted_labels, labels=labels)
    
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=labels, yticklabels=labels, annot_kws={"size": 16})
    plt.title('Blue Team AI Detection Accuracy (Llama 3.1)', fontsize=16)
    plt.ylabel('Actual Label', fontsize=14)
    plt.xlabel('Predicted Label', fontsize=14)
    
    # Save the graphic directly to your project folder
    output_image = "../data/detection_efficacy_matrix.png"
    plt.savefig(output_image, bbox_inches='tight', dpi=300)
    print(f"[+] Visualization saved successfully to: {output_image}")

if __name__ == "__main__":
    run_evaluation()