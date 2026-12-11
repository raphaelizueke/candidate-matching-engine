candidates =[
    {"name" : "Alex", "experience": 3, "skills" : ["Java", "MySql", "Spring"]},
    {"name" : "Lucia", "experience": 1, "skills" : ["Accounting", "Bookkeeping", "Law"]},
    {"name" : "Kate", "experience": 6, "skills" : ["Java", "Kotlin", "Python"]}
]

for candidate in candidates:
    print("\n" + "Name :" + f"{candidate["name"]}" + "\n" + "Experience: " + f"{candidate["experience"]}"
    + "\n" + "Skills:" + ",".join(candidate["skills"]));

for candidate in candidates:
    if("Java" in candidate["skills"]):
        print(candidate["name"]);

required_skills = ["Java", "Spring"];
for candidate in candidates:
    is_match = True;
    for skill in required_skills:
        if(skill not in candidate["skills"]):
            is_match = False;
    if(is_match):
        print(f"\n{candidate["name"]}"  
              f"\nExperience: {candidate["experience"]}"
              f"\nSkills:" + ",".join(candidate["skills"]))
