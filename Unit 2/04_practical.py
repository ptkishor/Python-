"""Practical for Topic 22: Inserting list elements."""

students = ["Prashant", "Rahul", "Kundan"]

students.append("Aman")
students.insert(1, "Shivam")

new_students = ["Rohit", "Vikash"]

students.extend(new_students)

print(students)