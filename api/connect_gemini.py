from dotenv import load_dotenv
load_dotenv()
import os
API_KEY=os.getenv('GOOGLE_API_KEY')
# print(API_KEY)
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.5
)

response = llm.invoke("what is agentic AI?")

print(response.content)