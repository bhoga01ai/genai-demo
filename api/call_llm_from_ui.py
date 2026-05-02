import requests
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecurePlatformWarning)
import streamlit as st

st.title("Get llm reaponse from APi running Local - wrapper on top of gemini API")

question=st.text_input("Please enter your prompt")

submit=st.button("Submit")

if submit and question:
        url='http://localhost:8006/gemini'
        headers={
        "Content-Type":"application/json"
        }
        payload={
              "text": question
              }
        response=requests.post(url,headers=headers,data=json.dumps(payload),verify=False)
        print(response.text)
        st.write(response.text)
