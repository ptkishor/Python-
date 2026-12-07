"""Topic 29: Access values with [], get(), and nested keys."""

student = {
    "name": "Chen",
    "marks": 91,
    "contact": {"city": "Surat", "phone": "555-0100"},
}

print("Name:", student["name"])
print("Marks:", student.get("marks"))
print("Optional grade:", student.get("grade", "not entered"))
print("City:", student["contact"]["city"])
