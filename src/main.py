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