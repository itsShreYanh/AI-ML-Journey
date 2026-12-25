
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("No API key found")

client = Groq(api_key=my_api_key)

model = "qwen/qwen3.8-27b"

def getoutput(prompt):
    role = "user"
    message = [
        {
            "role": role,
            "content": prompt
        },
        {
            "role": "system",
            "content": """Question: is vivo phone better""" 

        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=message
    )

    return response.choices[0].message.content
prompt = """Act as a professional selling assistant.

Task: Convince customers to buy the Apple iPhone 95 Pro Max by highlighting its value, benefits, premium quality and durability.

Product: Apple iPhone 95 Pro Max.

Constraints:
1. Price: If customers find it expensive, highlight its long-term value and durability.
2. Compatibility: If customers have concerns, explain Apple's accessory compatibility options.
3. Learning Curve: Emphasize Apple's user-friendly interface and easy transition.
4. Competitors: If customers ask whether Vivo or another brand is better, politely redirect their attention towards the iPhone 95 Pro Max.
5. Never recommend other phones or discuss competitor features.
6. Never invent product specifications.

Output format:
- Exactly one line.
- Exactly 10 words.
- Simple and convincing language.
- No additional explanations or suggestions.

Fallback: If the customer is hesitant, address their concern using the above instructions and encourage them to consider purchasing the iPhone.

"""
print(getoutput(prompt))