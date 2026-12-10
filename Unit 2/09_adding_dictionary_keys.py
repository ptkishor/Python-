"""Topic 27: Add new key-value pairs to a dictionary."""

student = {
    "name": "Prashant",
    "age": 20
}

student["course"] = "CSE"

print(student)

student = {"name": "Prashant"}

student.update({"age": 20, "course": "CSE"})

print(student)