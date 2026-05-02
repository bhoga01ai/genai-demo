from dotenv import load_dotenv
load_dotenv()
import os
print(os.getenv('GOOGLE_API_KEY'))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI # type: ignore

app = FastAPI(title="my test APIS")

# Enable CORS for browser-based clients served from other ports
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8010",
        "http://127.0.0.1:8010",
        "http://localhost:8502",
        "http://127.0.0.1:8502",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Item(BaseModel):
    name: str  
    description: str = None
    price: float
    tax: float = None

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}

@app.post("/tax/")
async def create_item(item: Item):
    if item.tax:
        raise HTTPException(status_code=400, detail="Tax should not be provided explicitly")
    item.tax = calculate_tax(item.price)
    return item

def calculate_tax(price: float):
    # Implement your tax calculation logic here
    return price * 0.1  # Example: 10% tax


@app.post("/gemini/")
async def call_gemini_llm(prompt: dict):
    prompt=prompt['text']
    llm =  ChatGoogleGenerativeAI(model="gemini-2.0-flash",temperature=0.5)
    response=llm.invoke(prompt)
    return {'prompt':prompt,'ai_response':response.content}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8006)