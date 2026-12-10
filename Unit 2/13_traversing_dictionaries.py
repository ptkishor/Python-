"""Topic 31: Traverse dictionary keys, values, and key-value pairs."""

student = {
    "name": "Prashant",
    "age": 20,
    "course": "CSE"
}


# for key in student:
#     print(key)

for value in student.values():
    print(value)


for key, value in student.item():
    print(key, ":", value)
    