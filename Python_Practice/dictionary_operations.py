student = {
    "name": "Meena",
    "department": "CSE",
    "year": 3
}

print("Original Dictionary:", student)

student["college"] = "Panimalar Engineering College"
print("After Adding:", student)

student["year"] = 4
print("After Updating:", student)

student.pop("department")
print("After Removing:", student)

print("Student Name:", student["name"])
print("Keys:", student.keys())
print("Values:", student.values())