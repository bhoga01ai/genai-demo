import yfinance as yf
import vertexai
import os
from dotenv import load_dotenv
load_dotenv()
gcp_access_token=os.getenv('gcp_access_token')

from google.oauth2 import credentials
cred=credentials.Credentials(token=gcp_access_token)

print(cred)
vertexai.init(project='applied-shade-440515-d2',credentials=cred)
from vertexai.preview.generative_models import (
    FunctionDeclaration,
    GenerativeModel,
    Part,
    Tool,
)   

# Function to Get Stock Price
def get_stock_price(parameters):
    ticker = parameters['ticker']
    print(ticker)
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1d")
    if not hist.empty:
        return {"price": hist['Close'].iloc[-1]}
    else:
        return {"error": "No data available"}

# Tools
tools = Tool(function_declarations=[
    FunctionDeclaration(
        name="get_stock_price",
        description="Get the current stock price of a given company",
        parameters={
            "type": "object",
            "properties": {
                "ticker": {
                    "type": "string",
                    "description": "Stock ticker symbol"
                }
            }
        },
    )
])

# Model Initialization
model = GenerativeModel("gemini-2.0-flash-exp", 
                        generation_config={"temperature": 0},
                        tools=[tools])
chat = model.start_chat()

while True:
    # Send a prompt to the chat
    prompt = input("Enter user prompt(type Exit to quit):")
    if not prompt=='Exit':

        response = chat.send_message(prompt)

        # Check for function call and dispatch accordingly
        function_call = response.candidates[0].content.parts[0].function_call
        print(function_call)
        # Dispatch table for function handling
        function_handlers = {
            "get_stock_price": get_stock_price,
        }

        if function_call is None:
            print("No Symbol found")
            print("Chat Response:", response.text)
            break
        else:

            if function_call.name in function_handlers:
                function_name = function_call.name

                # Directly extract arguments from function call
                args = {key: value for key, value in function_call.args.items()}

                # Call the function with the extracted arguments
                if args:
                    function_response = function_handlers[function_name](args)

                    # Sending the function response back to the chat
                    response = chat.send_message(
                        Part.from_function_response(
                            name=function_name,
                            response={
                                "content": function_response,
                            }
                        ),
                    )

                    chat_response = response.candidates[0].content.parts[0].text
                    print("Chat Response:", chat_response)
                else:
                    print("No arguments found for the function.")
            else:
                print("Chat Response:", response.text)
    else:
        break