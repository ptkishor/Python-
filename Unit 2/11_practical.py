"""Practical for Topic 29: Accessing dictionary values."""

student = {
    "name": "Prashant",
    "age": 20,
    "course": "CSE"
}

print(student.get("name"))
print(student["age"])

print(student.get("marks", 0))