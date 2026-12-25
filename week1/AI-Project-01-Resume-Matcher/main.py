import os
from JobDescription import extract_job
from candidate import extract_candidate
from matcher import matcher

folder = "resume"
files = os.listdir(folder)

job = extract_job()
results = []

for file in files:
    if file.lower().endswith((".pdf", ".docx")):
        file_path = os.path.join(folder, file)

        try:
            candidate = extract_candidate(file_path)
            result = matcher(candidate, job)

            results.append(result)

        except Exception as e:
            print(f"Failed: {file} - {e}")
passed_candidates = []

for result in results:
    if "Decision: PASS" in result:
        passed_candidates.append(result)
print("Passed Candidates:")
for candidate in passed_candidates:
    print(candidate)
print("MAIN FINISHED")