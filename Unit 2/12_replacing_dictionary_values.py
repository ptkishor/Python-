"""Topic 30: Replace a dictionary value by assigning to its key."""

student = {
    "name": "Prashant",
    "age": 20,
    "marks": 70
}


student["marks"] = 90 
print(student)

student.update({"marks": 95})

print(student)