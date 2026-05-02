
# Import necessary modules
import streamlit as st
import streamlit.components.v1 as components
from generate_knowledge_graph import generate_knowledge_graph

st.set_page_config(
    page_icon=None, 
    layout="wide", 
    initial_sidebar_state="auto", 
    menu_items=None
)

st.title("Knowledge Graph From Text")

st.sidebar.title("Input document")
input_method = st.sidebar.radio(
    "Choose an input method:",
    ["Upload txt", "Input text", "URL"],
)

physics_options = st.sidebar.text_area("Customize Graph Physics (JSON format)", height=150)

def get_url_content(url):
    return web_fetch(prompt=f"Fetch the content of the URL {url}")

if input_method == "Upload txt":
    uploaded_file = st.sidebar.file_uploader(label="Upload file", type=["txt"])
    
    if uploaded_file is not None:
        text = uploaded_file.read().decode("utf-8")
 
        if st.sidebar.button("Generate Knowledge Graph"):
            with st.spinner("Generating knowledge graph..."):
                net = generate_knowledge_graph(text, physics_options)
                st.success("Knowledge graph generated successfully!")
                
                output_file = "knowledge_graph.html"
                net.save_graph(output_file) 

                HtmlFile = open(output_file, 'r', encoding='utf-8')
                components.html(HtmlFile.read(), height=1000)

elif input_method == "URL":
    url = st.sidebar.text_input("Enter URL")
    if st.sidebar.button("Generate Knowledge Graph"):
        with st.spinner("Generating knowledge graph..."):
            content = get_url_content(url)
            net = generate_knowledge_graph(content, physics_options)
            st.success("Knowledge graph generated successfully!")
            
            output_file = "knowledge_graph.html"
            net.save_graph(output_file) 

            HtmlFile = open(output_file, 'r', encoding='utf-8')
            components.html(HtmlFile.read(), height=1000)
else:
    text = st.sidebar.text_area("Input text", height=300)

    if text:
        if st.sidebar.button("Generate Knowledge Graph"):
            with st.spinner("Generating knowledge graph..."):
                net = generate_knowledge_graph(text, physics_options)
                st.success("Knowledge graph generated successfully!")
                
                output_file = "knowledge_graph.html"
                net.save_graph(output_file) 

                HtmlFile = open(output_file, 'r', encoding='utf-8')
                components.html(HtmlFile.read(), height=1000)