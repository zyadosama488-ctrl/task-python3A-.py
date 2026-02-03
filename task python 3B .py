studentds = [{"name":"zyad","grades":[85,93,90]},
             {"name" : "osama","grades":[90,82,80]},
             {"name": "ahmed","grades":[92,95,88]},
]
for student in studentds :
    grades = student["grades"]
    avereg  = sum(grades) / len(grades)
    print("name :",student["name"])
    print("average :",avereg)
    