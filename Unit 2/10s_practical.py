"""Practical for Topic 28: Removing dictionary keys."""

student = {
    "name": "Prashant",
    "age": 20,
    "course": "CSE"
}

removed = student.pop("age")

print(student)
print(removed)