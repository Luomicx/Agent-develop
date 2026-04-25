from dotenv import load_dotenv
import os
from langchain_openrouter import ChatOpenRouter
from pydantic import SecretStr

load_dotenv("config/.env")

api_key = os.getenv("OPENROUTER_API_KEY")

# Convert the plain string API key to a SecretStr expected by ChatOpenRouter
api_key_secret = SecretStr(api_key) if api_key else None

llm = ChatOpenRouter(
    api_key=api_key_secret,
    model="tencent/hy3-preview:free",
    temperature=0.7,
    max_tokens=1024,
)

response = llm.invoke("怎么评价人工智能")
print(response)
