# Text to SQL

This project is a Streamlit application that converts natural language questions into SQL queries. The application is designed to work with a SQLite database named `STUDENT.db` which contains a `STUDENT` table with the following columns:

*   `name` (TEXT)
*   `class` (TEXT)
*   `section` (TEXT)
*   `marks` (INTEGER)

## How it works

The application uses a large language model to understand the user's question and generate the corresponding SQL query. The generated query is then executed on the `STUDENT.db` database, and the results are displayed to the user.

## How to run the application

1.  Install the required packages:
    ```
    pip install -r requirement.txt
    ```
2.  Run the Streamlit application:
    ```
    streamlit run app.py
    ```
