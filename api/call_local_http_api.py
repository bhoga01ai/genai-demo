import requests
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecurePlatformWarning)

url='http://localhost:8005/tax'
headers={
    "Content-Type":"application/json"
}

payload={
  "name": "Product A",
  "description": "A great product",
  "price": "200.0"
}

response=requests.post(url,headers=headers,data=json.dumps(payload),verify=False)

print(response.text)



#2
url='http://localhost:8005/gemini'
headers={
    "Content-Type":"application/json"
}

payload={
  "text": "why did roman empire failed",
}

response=requests.post(url,headers=headers,data=json.dumps(payload),verify=False)

print(response.text)