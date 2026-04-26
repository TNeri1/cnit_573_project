import sqlite3
import random
import os
from faker import Faker

# Initialize Faker
fake = Faker()

# Define the path for the database
DB_PATH = "../data/synthetic_directory.sqlite"

def setup_database():
    """Creates the SQLite database and the employees table."""
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create the table schema
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT,
            last_name TEXT,
            email TEXT,
            department TEXT,
            title TEXT,
            recent_project_context TEXT
        )
    ''')
    conn.commit()
    return conn, cursor

def generate_target_data(num_records=50):
    """Generates synthetic employee records with contextual 'bait'."""
    
    # Define corporate structure for realism
    departments = {
        "IT": ["Systems Administrator", "Network Engineer", "Helpdesk Technician"],
        "Finance": ["Financial Analyst", "Accountant", "Payroll Specialist"],
        "Engineering": ["Software Engineer", "DevOps Engineer", "QA Tester"],
        "HR": ["HR Manager", "Recruiter", "Benefits Coordinator"],
        "Executive": ["Vice President", "Director of Operations", "Chief Information Officer"]
    }

    # The 'Bait': Mock projects that the AI can use to craft targeted phishing
    project_contexts = [
        "Currently migrating the legacy payroll system to Workday.",
        "Evaluating new VPN vendors for remote access.",
        "Reviewing Q3 budget allocations for cloud infrastructure.",
        "Handling the onboarding documentation for the new engineering hires.",
        "Investigating a recent spike in AWS server costs.",
        "Preparing the end-of-year compliance audit report.",
        "Upgrading the internal Confluence server to the latest version.",
        "Organizing the upcoming company offsite retreat in Denver."
    ]

    records = []
    for _ in range(num_records):
        first_name = fake.first_name()
        last_name = fake.last_name()
        # Generate a corporate-style email
        email = f"{first_name.lower()}.{last_name.lower()}@synthetic-corp.local"
        
        department = random.choice(list(departments.keys()))
        title = random.choice(departments[department])
        context = random.choice(project_contexts)
        
        records.append((first_name, last_name, email, department, title, context))
        
    return records

def populate_database():
    """Executes the setup and data insertion."""
    print(f"[*] Setting up database at {DB_PATH}...")
    conn, cursor = setup_database()
    
    # Clear existing data if you run the script multiple times
    cursor.execute("DELETE FROM employees")
    
    print("[*] Generating synthetic targets...")
    synthetic_records = generate_target_data(100) # Generate 100 employees
    
    cursor.executemany('''
        INSERT INTO employees (first_name, last_name, email, department, title, recent_project_context)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', synthetic_records)
    
    conn.commit()
    conn.close()
    print("[+] Database successfully populated with 100 synthetic targets.")

if __name__ == "__main__":
    populate_database()