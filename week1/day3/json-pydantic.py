
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("No API key found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
#import pydantic and create a model to extract information from the text
role = "user"
from pydantic import BaseModel
class StudentInfo(BaseModel):
    name: str
    age: int
    location: str
    field_of_study: str
    programming_languages_known: list[str]
schma = StudentInfo.model_json_schema()
response_format = {
    "type": "json_object"}
text="A student named Rahul Sharma is 21 years old and lives in Bhopal, India. He is pursuing Computer Science Engineering. He knows Python, Java, and C++. He has completed 3 projects and has a GPA of 8.5. He is currently learning Artificial Intelligence and Machine Learning. He is available for internships and his email is rahul@example.com"


message = [
    {
        "role": "system",
        "content": f"You are a helpful assistant that extracts information from text and returns it in the following JSON format: {schma}"
    },
     {
        "role": "user",
        "content": text
    }
]

response = client.chat.completions.create(
    model=model,
    messages=message,

)
result = response.choices[0].message.content

student = StudentInfo.model_validate_json(result)

print(student)
print(student.name)
print(response.choices[0].message.content)

#read json
import json
raw_json=result 
data_file = json.loads(raw_json)
tik=StudentInfo(**data_file)
print(tik.name)