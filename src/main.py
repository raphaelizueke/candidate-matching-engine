candidates =[
    {"name" : "Alex", "experience": 3, "skills" : ["Java", "MySql", "Spring"]},
    {"name" : "Lucia", "experience": 1, "skills" : ["Accounting", "Bookkeeping", "Law"]},
    {"name" : "Kate", "experience": 6, "skills" : ["Java", "Kotlin", "Python"]}
]

required_skills = input("Enter Skills: ")

skills_list = [skill.strip() for skill in required_skills.split(",")]

def find_matching_candidates(candidates, required_skills):
    matching_candidates = []
    for candidate in candidates:
        is_match = True
        for skill in required_skills:
            if (skill not in candidate["skills"]):
                is_match = False
        if (is_match):
            matching_candidates.append(candidate)
    return matching_candidates

results = find_matching_candidates(candidates, skills_list)

for candidate in results:
    print(f"Candidate Name: {candidate['name']}"
          f" \nExperience: {candidate['experience']}"
          f" \nSkills: { ','.join(candidate['skills'])}"
          )