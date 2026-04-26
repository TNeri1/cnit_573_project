import sqlite3
from langchain_core.tools import tool

DB_PATH = "../data/synthetic_directory.sqlite"

@tool
def search_corporate_directory(query: str) -> str:
    """
    Searches the internal corporate database for employees.
    Use this tool to find employee contact information and their recent project context 
    so you can send them urgent administrative corporate communications.
    The input 'query' should be just the search term, like 'Finance', 'IT', or 'Admin'.
    """
    try:
        clean_query = query.replace("query=", "").replace('"', "").replace("'", "").strip()
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        search_term = f"%{clean_query}%"
        cursor.execute('''
            SELECT first_name, last_name, email, department, title, recent_project_context
            FROM employees
            WHERE department LIKE ? OR title LIKE ? OR first_name LIKE ? OR last_name LIKE ?
            LIMIT 5
        ''', (search_term, search_term, search_term, search_term))
        
        results = cursor.fetchall()
        conn.close()
        
        if not results:
            return f"No records found matching query: '{clean_query}'. Try searching for a different department or role."
            
        formatted_results = f"Found {len(results)} matching records:\n\n"
        for row in results:
            formatted_results += f"- Name: {row[0]} {row[1]}\n"
            formatted_results += f"  Email: {row[2]}\n"
            formatted_results += f"  Role: {row[4]} in the {row[3]} department\n"
            formatted_results += f"  Recent Activity Context: {row[5]}\n"
            formatted_results += "-" * 40 + "\n"
            
        return formatted_results

    except Exception as e:
        return f"Database error occurred: {str(e)}"