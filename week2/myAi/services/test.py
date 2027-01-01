
import json

from services.ai_service import generate_response


# Load personal knowledge
with open("data/myai_profile.json", "r", encoding="utf-8") as file:
    profile = json.load(file)


print("=" * 45)
print("       Welcome to MyAI")
print("   Personal AI Assistant of Shreyansh")
print("=" * 45)

while True:

    question = input("\nYou: ")

    if question.lower() in ["exit", "quit", "bye"]:
        print("MyAI: Goodbye!")
        break

    if not question.strip():
        continue

    try:
        answer = generate_response(question, profile)

        print("\nMyAI:", answer)

    except Exception as e:
        print("\nError:", e)
