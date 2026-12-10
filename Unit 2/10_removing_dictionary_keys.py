"""Topic 28: Remove dictionary entries with del, pop(), and clear()."""

student = {
    "name": "Prashant",
    "age": 20,
    "course": "CSE"
}

removed = student.pop("age")

print(student)
print(removed)

student = {
    "name": "Prashant",
    "age": 20
}


del student["age"]
print(student)


student = {
    "name": "Prashant", 
    "age": 20
    }

student.clear()

print(student)