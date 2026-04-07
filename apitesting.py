import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
key = os.getenv("API_KEY")

print(f"Loaded API Key: {key}")

client = OpenAI(api_key=key)

response = client.chat.completions.create(
  model="gpt-4o",
  messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)