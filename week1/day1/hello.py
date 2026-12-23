
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("No API key found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

role = "user"
prompt = "Best cars of Kia"

message = [
    {
        "role": role,
        "content": prompt
    }
]

response = client.chat.completions.create(
    model=model,
    messages=message
)

print(response.choices[0].message.content)
