candidates =[
    {"name" : "Alex", "experience": 3, "skills" : ["Java", "MySql", "Spring"]},
    {"name" : "Lucia", "experience": 1, "skills" : ["Accounting", "Bookkeeping", "Law"]},
    {"name" : "Kate", "experience": 6, "skills" : ["Java", "Kotlin", "Python"]}
]


def get_required_skills():
    while (True):
        required_skills = input("Enter Skills: ")
        cleaned_list = [skill.strip() for skill in required_skills.split(",")]
        if (required_skills and
                not any(skill == "" for skill in cleaned_list) ):
            return cleaned_list
        else:
            print("Invalid Skills. Please enter valid skills")

def get_min_experience():
    while(True):
        try:
            min_experience = int(input("Enter Minimum Years of Experience:"))
            if(min_experience < 0):
                raise ValueError("Minimum Experience cannot be negative")
            else:
                return min_experience
        except ValueError:
                print("Invalid Input. Please enter valid, non-negative number")

def find_matching_candidates(candidates, required_skills, min_experience):
    matching_candidates = []
    for candidate in candidates:
        is_match = True
        if(candidate["experience"] < min_experience):
            is_match = False
        for skill in required_skills:
            if (skill not in candidate["skills"] ):
                is_match = False
                break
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

#run only on main not imports
if __name__ == "__main__":
    results = find_matching_candidates(candidates = candidates, required_skills = get_required_skills(),
                                   min_experience = get_min_experience())
    display_matched_candidates(results)