from dotenv import load_dotenv
from core.llm import get_llm

load_dotenv()

llm = get_llm()

response = llm.invoke("Explain what a meeting summary is in two sentences.")

print(response.content)

# import os
# from dotenv import load_dotenv

# load_dotenv(override=True)

# key = os.getenv("OPENAI_API_KEY")

# print("Key loaded:", key[:6] if key else "No key found")
# print("Environment variable source:", os.environ.get("OPENAI_API_KEY", "Not set")[:6])