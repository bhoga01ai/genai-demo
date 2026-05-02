from dotenv import load_dotenv
load_dotenv()
from qdrant_client import QdrantClient

import os
print(os.getenv('QDRANT_API_KEY'))

qdrant_client = QdrantClient(
    url="https://3bfb46b1-a7a7-4827-864a-7b1c8e9afe4b.us-east4-0.gcp.cloud.qdrant.io:6333", 
    api_key=os.getenv('QDRANT_API_KEY')
)

print(qdrant_client.get_collections())