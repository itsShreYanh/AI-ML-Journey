def extract_job():
    import os
    from dotenv import load_dotenv
    from groq import Groq
    from pydantic import BaseModel
    load_dotenv()
    my_api_key = os.getenv("GROQ_API_KEY")
    if not my_api_key:
        raise ValueError("No API key found")    
    client = Groq(api_key=my_api_key)
    model = "openai/gpt-oss-120b"

    role = "user"
    class JobDescription(BaseModel):
        job_title: str
        skills_required: list[str]
        cgpa_required: float
        education_required: str
    schema = JobDescription.model_json_schema()
    response_format = {
        "type": "json_object"
    }
    text = "We are looking for a Software Engineer with experience in Python and Java. The candidate should have a minimum CGPA of 8.0 and a Bachelor's degree in Computer Science or related field."
    message = [
        {
            "role": "system",
            "content": f"You are a helpful assistant that extracts information from text and returns it in the following JSON format: {schema}"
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
    job_description = JobDescription.model_validate_json(result)
    return job_description