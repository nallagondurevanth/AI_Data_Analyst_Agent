
import os
import sqlite3
from dotenv import load_dotenv
from google import genai
from visualization import create_chart

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Create a client
client = genai.Client(api_key=api_key)

DATABASE = "sales.db"

# Function 1: Convert English question to SQL
def generate_sql(question):
    prompt = f"""
You are an expert SQL developer.
Convert the user's question into a SQLite SQL query.

Database name: sales.db
Table name: sales

Schema:
sales(
    order_id INTEGER,
    product TEXT,
    region TEXT,
    sales INTEGER,
    quantity INTEGER,
    date TEXT
)

Rules:
1. Return only SQL.
2. Do not explain anything.
3. Do not use markdown symbols.
4. Use SQLite syntax.

User Question:
{question}
"""
    response = client.models.generate_content(
        model="models/gemini-2.0-flash",
        contents=prompt
    )
    return response.text.strip()

# Function 2: Execute SQL
def execute_sql(sql):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute(sql)
    results = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    connection.close()
    return columns, results

# Function 3: Explain results
def explain_result(question, columns, results):
    prompt = f"""
You are a senior business data analyst.

User asked:
{question}

Database result:

Columns:
{columns}

Rows:
{results}

Explain the findings in simple business language.
Give:
1. A direct answer
2. Key insights
3. Short recommendation if applicable
"""
    response = client.models.generate_content(
        model="models/gemini-2.0-flash",
        contents=prompt
    )
    return response.text

# Main AI Agent
def ask_agent(question):
    print("\nUnderstanding your question...")
    sql = generate_sql(question)
    print("\nGenerated SQL:")
    print(sql)
    columns, results = execute_sql(sql)
    answer = explain_result(question, columns, results)
    return answer
