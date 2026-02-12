# # from dotenv import load_dotenv
# # import os
# # import streamlit as st
# # from google import generativeai as genai    
# # import sqlite3


# # load_dotenv() ##load the all the environment variables from the .env file
# # GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") ##get the value of the GOOGLE_API_KEY environment variable
# # genai.configure(api_key=GOOGLE_API_KEY) ##configure the google generative ai client

# # ##funtion To load the Google GenAI model and provide the response for the given question and prompt
# # def get_gemini_response(question,prompt):
# #     # model = genai.GenerativeModel('gemini-1.5-pro')
# #     model = genai.GenerativeModel("gemini-1.5-flash")

# #     response = model.generate_content([prompt[0],question])
# #     return response.text

# # ##function retrive the query result from the database and return the result 
# # def read_sql_query(sql,db):
# #     conn = sqlite3.connect(db)
# #     c = conn.cursor()
# #     c.execute(sql)
# #     rows = c.fetchall()
# #     for row in rows:
# #         print(row)
# #         return rows
    
# # ##defien your prompt here

# # prompt =[
# #      """you are an expert in converting english questions to SQL code!
# # the sql database has a table named 'students' with the following columns:
# # - id: INTEGER PRIMARY KEY
# # - name: TEXT
# # - age: INTEGER,
# # \n\nexample 1 - how many entries of records are present in the students table?
# # the sql command will be something like like this SELECT COUNT(*) FROM students;
# # \n\nexample 2 - list all the names of students who are older than 22 years?
# # the sql command will be something like like this SELECT name FROM students WHERE age > 22;
# # \n\nexample 3 - what is the average age of the students in the table?
# # the sql command will be something like like this SELECT AVG(age) FROM students;
# # \n\nexample 4 - list all the student names and their ages in ascending order of age?
# # the sql command will be something like like this SELECT name, age FROM students ORDER BY age ASC;\n\nNow, generate the SQL command for the given question.
# # Make sure to provide
# # also the sql code should not have in ''' in beginning or end and sql word in output

# # """
# # ]

# # ##streamlit app code starts here
# # st.set_page_config(page_title="SQL Query Generator using Google Gemini-1.5 Flash",layout="wide")
# # st.header("gemini app to retrive SQL data")

# # question = st.text_input("Input:",key="input")

# # submit = st.button("ask the question")

# # #if submit button is clicked
# # if submit:
# #     response= get_gemini_response(question,prompt)
# #     response=read_sql_query(response,"student.db")
# #     st.subheader("the response is:")
# #     for row in response:
# #         print(row)
# #         st.header(row)


# from dotenv import load_dotenv
# import os
# import streamlit as st
# from google import genai
# import sqlite3


# # =========================
# # Load Environment Variables
# # =========================
# load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# # Create Gemini client (NEW SDK)
# client = genai.Client(api_key=GOOGLE_API_KEY)


# # =========================
# # Gemini Response Function
# # =========================
# def get_gemini_response(question, prompt):
#     full_prompt = f"{prompt[0]}\n{question}"

#     response = client.models.generate_content(
#         model="gemini-2.0-flash",
#         contents=full_prompt,
#     )

#     return response.text.strip()


# # =========================
# # SQL Execution Function
# # =========================
# def read_sql_query(sql, db):
#     conn = sqlite3.connect(db)
#     cursor = conn.cursor()

#     try:
#         cursor.execute(sql)
#         rows = cursor.fetchall()
#         conn.commit()
#         return rows
#     except Exception as e:
#         return [("SQL Error:", str(e))]
#     finally:
#         conn.close()


# # =========================
# # Prompt
# # =========================
# prompt = [
#     """You are an expert in converting English questions to SQL code!

# The SQL database has a table named 'students' with the following columns:
# - id: INTEGER PRIMARY KEY
# - name: TEXT
# - age: INTEGER

# Example 1:
# How many records are present in the students table?
# SQL:
# SELECT COUNT(*) FROM students;

# Example 2:
# List all names of students older than 22?
# SQL:
# SELECT name FROM students WHERE age > 22;

# Example 3:
# What is the average age?
# SQL:
# SELECT AVG(age) FROM students;

# Example 4:
# List all names and ages ordered by age ascending?
# SQL:
# SELECT name, age FROM students ORDER BY age ASC;

# Now generate ONLY the SQL query for the given question.
# Do not include ``` or the word SQL.
# """
# ]


# # =========================
# # Streamlit UI
# # =========================
# st.set_page_config(
#     page_title="SQL Query Generator using Gemini 1.5 Flash",
#     layout="wide"
# )

# st.header("Gemini App to Retrieve SQL Data")

# question = st.text_input("Ask your question:")

# submit = st.button("Ask the Question")

# if submit and question:
#     # Step 1: Generate SQL from Gemini
#     generated_sql = get_gemini_response(question, prompt)

#     st.subheader("Generated SQL Query:")
#     st.code(generated_sql, language="sql")

#     # Step 2: Execute SQL
#     result = read_sql_query(generated_sql, "student.db")

#     st.subheader("Query Result:")
#     for row in result:
#         st.write(row)



import streamlit as st
import sqlite3
import requests

# =========================
# Ollama Response Function
# =========================
def get_llama_response(question, prompt):
    full_prompt = f"""
    {prompt[0]}

    Question: {question}

    Generate ONLY the SQL query.
    Do not include ``` or the word SQL.
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",   # You can change to mistral if system is slow
            "prompt": full_prompt,
            "stream": False
        }
    )

    return response.json()["response"].strip()


# =========================
# SQL Execution Function
# =========================
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    try:
        cursor.execute(sql)
        rows = cursor.fetchall()
        conn.commit()
        return rows
    except Exception as e:
        return [("SQL Error:", str(e))]
    finally:
        conn.close()


# =========================
# Prompt
# =========================
prompt = [
"""You are an expert SQL query generator.

The database contains one table named 'students' with the following columns:

- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- name (TEXT NOT NULL)
- age (INTEGER)
- email (TEXT)
- department (TEXT)
- grade (REAL)

Your task:
Convert the user's English question into a valid SQLite SQL query.

Important Rules:
- Return ONLY the SQL query.
- Do NOT add explanations.
- Do NOT use markdown formatting.
- Do NOT include ``` or the word SQL.
- The query must be valid SQLite syntax.
- If the question is unrelated to the table, return:
  SELECT 'Invalid Question';

Examples:

Question: How many total students are there?
Answer:
SELECT COUNT(*) FROM students;

Question: List all students older than 22.
Answer:
SELECT * FROM students WHERE age > 22;

Question: Show names and emails of students from Computer Science department.
Answer:
SELECT name, email FROM students WHERE department = 'Computer Science';

Question: What is the average grade of students?
Answer:
SELECT AVG(grade) FROM students;

Question: List all students ordered by grade descending.
Answer:
SELECT * FROM students ORDER BY grade DESC;

Question: Show students from Mechanical department with grade greater than 7.5.
Answer:
SELECT * FROM students WHERE department = 'Mechanical' AND grade > 7.5;
"""
]





# =========================
# Streamlit UI
# =========================
st.set_page_config(
    page_title="SQL Query Generator using Ollama (Free Local LLM)",
    layout="wide"
)

st.header("🧠 SQL Query Generator using Ollama (FREE)")

question = st.text_input("Ask your question:")

submit = st.button("Ask the Question")

if submit and question:
    # Step 1: Generate SQL from Ollama
    generated_sql = get_llama_response(question, prompt)

    st.subheader("Generated SQL Query:")
    st.code(generated_sql, language="sql")

    # Step 2: Execute SQL
    result = read_sql_query(generated_sql, "student.db")

    st.subheader("Query Result:")
    for row in result:
        st.write(row)
