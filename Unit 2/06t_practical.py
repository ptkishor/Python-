"""Practical for Topic 24: Searching lists."""

students = ["Prashant", "Rahul", "Mohit"]

print("Prashant" in students)

if "Prashant" in students:
    print("Student found")
else: 
    print("Student not found")

position = students.index("Prashant")

print(position)

print("LC" not in students)
