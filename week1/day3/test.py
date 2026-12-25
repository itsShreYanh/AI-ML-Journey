import json
with open("candidate.json", "r") as f:
    candidate_data = json.load(f)
with open("jobs.json", "r") as f:
    job_data = json.load(f)
def normalize(value):
    return value.strip().lower()
name = candidate_data["name"]
name = normalize(name)
skills = candidate_data["skills"]
normalized_skills = [normalize(skill) for skill in skills]
email = candidate_data["email"]
email = normalize(email)
education = candidate_data["education"]
education = normalize(education)
required_education = job_data["education_required"]
cgpa = candidate_data["cgpa"]
cgpa = float(cgpa)
required_cgpa = job_data["cgpa_required"]
required_cgpa = float(required_cgpa)
required_skills = job_data["skills_required"]
normalized_required_skills = [normalize(skill) for skill in required_skills]


matching_skills = set(normalized_skills).intersection(set(normalized_required_skills))
count_matching_skills = len(matching_skills)
skill_match_percentage = (count_matching_skills / len(normalized_required_skills)) * 100 if normalized_required_skills else 0
