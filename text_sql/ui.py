import streamlit as st
import requests
import pandas as pd

# Set the title of the Streamlit app
st.title("Text-to-SQL Interface")

# Input for the user's question
question = st.text_input("Enter your question:")

# Button to submit the question
if st.button("Get Answer"):
    if question:
        try:
            # API endpoint
            api_url = "http://localhost:8081/text-to-sql"
            
            # Make the request to the API
            response = requests.post(api_url, json={"question": question})
            
            # Check if the request was successful
            if response.status_code == 200:
                data = response.json()
                
                # Display the generated SQL query
                st.subheader("Generated SQL Query")
                st.code(data["sql_query"], language="sql")
                
                # Display the data as a table
                st.subheader("Query Result")
                if data["data"]:
                    # Assuming the data is a list of lists, which is what cursor.fetchall() returns
                    # We need to get the column names from somewhere, for now, we'll just number them
                    # A more robust solution would be to get column names from the cursor description
                    df = pd.DataFrame(data["data"])
                    st.table(df)
                else:
                    st.write("No data returned from the query.")

                # Display the final answer
                st.subheader("Final Answer")
                st.write(data["answer"])
            else:
                st.error(f"Error from API: {response.text}")
        except Exception as e:
            st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a question.")