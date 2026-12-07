"""Topic 27: Add new key-value pairs to a dictionary."""

student = {"name": "Ben", "marks": 79}
print("Before:", student)

student["subject"] = "Python"  # Add a new key and value.
student["passed"] = True
student.update({"city": "Pune", "year": 1})

print("After adding details:", student)
