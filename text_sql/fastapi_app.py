from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Initialize the language model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)

# Initialize FastAPI app
app = FastAPI(
    title="Text-to-SQL API",
    description="An API to convert natural language questions to SQL queries and get answers from the STUDENT database.",
    version="1.0.0"
)

# Pydantic model for the request body
class SQLRequest(BaseModel):
    question: str

# Prompt for generating SQL query
sql_prompt = """
You are an expert SQL generator. Your task is to convert natural language questions into SQL queries based on the provided database schema.

### Database Schema
- Table: `STUDENT`
  - `name` (TEXT): The name of the student.
  - `class` (INTEGER): The class the student is in.
  - `section` (TEXT): The section of the class.
  - `marks` (INTEGER): The marks obtained by the student.

### Instructions
- Given a question, generate a syntactically correct SQL query to retrieve the answer.
- Only output the SQL query. Do not include any other text, explanations, or markdown formatting.

### Examples
--
Question: How many students are in the database?
SQL:
SELECT COUNT(*) FROM STUDENT;
--
Question: Show me the names of all students in section 'B'.
SQL:
SELECT name FROM STUDENT WHERE section = 'B';
--
Question: What is the average marks for students in class 8?
SQL:
SELECT AVG(marks) FROM STUDENT WHERE class = 8;
--
Question: Find the names of students who have more than 90 marks.
SQL:
SELECT name FROM STUDENT WHERE marks > 90;
--
Question: {user_question}
SQL:
"""

@app.post("/text-to-sql")
async def text_to_sql(request: SQLRequest):
    """
    Converts a natural language question to a SQL query and executes it.
    """
    try:
        # Generate SQL query
        prompt_with_question = sql_prompt.format(user_question=request.question)
        response = llm.invoke(prompt_with_question)
        sql_query = response.content.strip()

        # Execute SQL query
        conn = sqlite3.connect("text_sql/STUDENT.db")
        cursor = conn.cursor()
        cursor.execute(sql_query)
        data = cursor.fetchall()
        conn.close()

        # Format the data for the final answer
        context = " ".join(str(item) for row in data for item in row)

        # Generate final answer
        answer_prompt = f"Answer the following question based on the provided context.\n\nQuestion: {request.question}\nContext: {context}\n\nAnswer:"
        final_response = llm.invoke(answer_prompt)
        
        return {
            "sql_query": sql_query,
            "data": data,
            "answer": final_response.content
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)