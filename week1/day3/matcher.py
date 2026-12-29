def matcher(candidate, job):
    import os
    from pydoc import text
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
    from candidate import extract_candidate
    from JobDescription import extract_job
    def normalize(value):
        return value.strip().lower()
    name = normalize(candidate.name)
    skills = [normalize(skill) for skill in candidate.skills]
    education = normalize(candidate.education)
    candidate_cgpa = float(candidate.cgpa)
    required_education = normalize(job.education_required)
    required_cgpa = float(job.cgpa_required)
    required_skills = [normalize(skill) for skill in job.skills_required]
    message = [
        {
            "role": "system",
            "content": """
    You are an AI Resume Screening Assistant.

    Evaluate the candidate against the job description.

    Consider:
    - Required and semantically equivalent skills.
    - Missing required skills.
    - Relevant additional skills as a positive advantage.
    - Education level and relevance. Higher relevant education can be an advantage.
    - CGPA eligibility.
    - Overall suitability.

    Do not reject someone just for having a minor skill gap.
    Do not treat unrelated extra skills as an advantage.
    Never invent candidate qualifications.

    OUTPUT EXACTLY IN THIS SHORT FORMAT:

    Candidate: [Name]
    Match: [Percentage]%
    Decision: PASS / FAIL

    Reason: [One concise sentence explaining why the candidate passed or failed, mentioning the most important strengths or gaps.]

    Keep the entire report to a maximum of 3-4 lines.
    No long explanations, headings, extra sections, or JSON.
    """
        },
        {
            "role": "user",
            "content": f"""
    Screen this candidate for the following job.

    CANDIDATE:
    Name: {name}
    Skills: {skills}
    Education: {education}
    CGPA: {candidate_cgpa}

    JOB REQUIREMENTS:
    Position: {job.job_title}
    Required Skills: {required_skills}
    Required Education: {required_education}
    Minimum CGPA: {required_cgpa}

    Return the screening result in the exact format specified.
    """
        }
    ]
    response = client.chat.completions.create(
        model=model,   
        messages=message,
        max_completion_tokens=1000,
        temperature=0.4
    )
    result = response.choices[0].message.content
    

    return result