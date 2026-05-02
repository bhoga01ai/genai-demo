import streamlit as st
import requests
import json

# Define the base URL for the API
API_URL = "http://localhost:8002"

st.title("Qdrant API Interface")

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Create Collection", "Upload File", "Search", "Generate Response", "Delete Collection"])

if page == "Create Collection":
    st.header("Create a New Collection")
    collection_name = st.text_input("Collection Name")
    if st.button("Create"):
        if collection_name:
            try:
                response = requests.post(f"{API_URL}/create_collection", json={"collection_name": collection_name})
                if response.status_code == 200:
                    st.success(f"Collection '{collection_name}' created successfully.")
                else:
                    st.error(f"Error creating collection: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to the API: {e}")
        else:
            st.warning("Please enter a collection name.")

elif page == "Upload File":
    st.header("Upload a File to a Collection")
    file_name = st.text_input("File Name (e.g., 'sotu_address_obama.txt')")
    collection_name = st.text_input("Collection Name")
    if st.button("Upload"):
        if file_name and collection_name:
            try:
                response = requests.post(f"{API_URL}/upload_file", json={"file_name": file_name, "collection_name": collection_name})
                if response.status_code == 200:
                    st.success(f"File '{file_name}' uploaded to collection '{collection_name}' successfully.")
                else:
                    st.error(f"Error uploading file: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to the API: {e}")
        else:
            st.warning("Please enter both a file name and a collection name.")

elif page == "Search":
    st.header("Search in a Collection")
    query = st.text_input("Search Query")
    collection_name = st.text_input("Collection Name")
    limit = st.number_input("Limit", min_value=1, max_value=100, value=5)
    if st.button("Search"):
        if query and collection_name:
            try:
                response = requests.post(f"{API_URL}/search", json={"query": query, "collection_name": collection_name, "limit": limit})
                if response.status_code == 200:
                    results = response.json().get("results", [])
                    st.write("Search Results:")
                    for result in results:
                        st.write(f"**ID:** {result['id']}, **Score:** {result['score']}")
                        st.write(f"**Text:** {result['text']}")
                        st.write(f"**Source:** {result['source']}")
                        st.write("---")
                else:
                    st.error(f"Error searching: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to the API: {e}")
        else:
            st.warning("Please enter a query and a collection name.")

elif page == "Generate Response":
    st.header("Generate a Response")
    question = st.text_area("Question")
    collection_name = st.text_input("Collection Name")
    limit = st.number_input("Context Limit", min_value=1, max_value=100, value=5)
    model = st.selectbox("Model", ["openai/gpt-oss-120b", "qwen/qwen3-32b"])
    if st.button("Generate"):
        if question and collection_name:
            try:
                response = requests.post(f"{API_URL}/generate", json={"question": question, "collection_name": collection_name, "limit": limit, "model": model})
                if response.status_code == 200:
                    result = response.json()
                    st.write("Generated Response:")
                    st.write(result["response"])
                    st.write("Source Documents:")
                    for doc in result["source_documents"]:
                        st.write(f"**ID:** {doc['id']}, **Score:** {doc['score']}")
                        st.write(f"**Text:** {doc['text']}")
                        st.write(f"**Source:** {doc['source']}")
                        st.write("---")
                else:
                    st.error(f"Error generating response: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to the API: {e}")
        else:
            st.warning("Please enter a question and a collection name.")

elif page == "Delete Collection":
    st.header("Delete a Collection")
    collection_name = st.text_input("Collection Name")
    if st.button("Delete"):
        if collection_name:
            try:
                response = requests.delete(f"{APIURL}/collection/{collection_name}")
                if response.status_code == 200:
                    st.success(f"Collection '{collection_name}' deleted successfully.")
                else:
                    st.error(f"Error deleting collection: {response.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Failed to connect to the API: {e}")
        else:
            st.warning("Please enter a collection name.")