from unittest import result


def extract_candidate(file_path):
    from pypdf import PdfReader
    from docx import Document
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
    class CandidateInfo(BaseModel):
        name: str
        email: str
        phone: str
        education: str
        skills: list[str]
        cgpa: float
    schema = CandidateInfo.model_json_schema()
    response_format = {
        "type": "json_object"}
    text = ""

    if file_path.endswith(".pdf"):
        # Extract using PdfReader
        reader = PdfReader(file_path)
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

    elif file_path.endswith(".docx"):
        # Extract using Document
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

    else:
        # Unsupported file format
        raise ValueError("Unsupported file format. Use PDF or DOCX.")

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
    if not isinstance(text, str) or not text.strip():
        raise ValueError("No text extracted from resume")
    response = client.chat.completions.create(
        model=model,
        messages=message,
    )
    result = response.choices[0].message.content
    passed_candidates = []

    if "Decision: PASS" in result:
        passed_candidates.append(result)
    candidate = CandidateInfo.model_validate_json(result)
    return candidate
