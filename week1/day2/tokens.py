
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
prompt1 = "Hi!"
prompt2 = "Mom what are you doing today?"
prompt3 = "Best food for me under 10 dollars!!"
propts =[prompt1,prompt2,prompt3]
for prompt in propts:
    message_sys = {
    "role": "system",
    "content": "act as a mom"
}
    message = [
        message_sys,
        {
            
            "role": role,
            "content": prompt
        }
    ]
    response = client.chat.completions.create(
        model=model,
        messages=message,
        max_completion_tokens=300
    )
    usage = response.usage

    print(
        f"Prompt: {prompt} --> "
        f"Prompt tokens: {usage.prompt_tokens} | "
        f"Completion tokens: {usage.completion_tokens} | "
        f"Total tokens: {usage.total_tokens}"
    )
