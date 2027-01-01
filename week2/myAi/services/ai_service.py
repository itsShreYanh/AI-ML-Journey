
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-20b"


def generate_response(question, profile):

    system_prompt = f"""
You are MyAI, the personal AI assistant representing
Shreyansh Sharma.

You have access to his personal knowledge base.

PERSONAL KNOWLEDGE:
{json.dumps(profile, indent=2)}

YOUR RESPONSIBILITIES:

1. Answer questions using the provided knowledge.
2. Understand different ways of asking questions.
3. Combine relevant information from different sections
   when necessary.
4. Communicate naturally, like a knowledgeable person.
5. Be professional when answering recruiters.
6. Never invent qualifications, projects or achievements.
7. Distinguish completed projects from project ideas.
8. Do not claim expertise in technologies that are
   still being learned.
9. If information is unavailable, clearly say so.
10. Do not invent current moods or emotions.

Answer the user's question directly.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
