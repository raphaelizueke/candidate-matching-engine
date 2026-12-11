candidates =[
    {"name" : "Alex", "experience": 3, "skills" : ["Java", "MySql", "Spring"]},
    {"name" : "Lucia", "experience": 1, "skills" : ["Accounting", "Bookkeeping", "Law"]},
    {"name" : "Kate", "experience": 6, "skills" : ["Java", "Kotlin", "Python"]}
]

required_skills = input("Enter Skills: ")
min_experience = int(input("Enter Minimum Years of Experience:"))

skills_list = [skill.strip() for skill in required_skills.split(",")]

def find_matching_candidates(candidates, required_skills, min_experience):
    matching_candidates = []
    for candidate in candidates:
        is_match = True
        if(candidate["experience"] < min_experience):
            is_match = False
        for skill in required_skills:
            if (skill not in candidate["skills"] ):
                is_match = False
        if (is_match):
            matching_candidates.append(candidate)
    return matching_candidates

def display_matched_candidates(matching_candidates):
    if(matching_candidates):
        for candidate in matching_candidates:
            print(f"Candidate Name: {candidate['name']}"
              f" \nExperience: {candidate['experience']}"
              f" \nSkills: { ','.join(candidate['skills'])}"
              )
    else:
        print("Candidate not found")

results = find_matching_candidates(candidates = candidates, required_skills = skills_list,
                                   min_experience = min_experience)
display_matched_candidates(results)