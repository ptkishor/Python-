# What is a formatted file?
# A formatted file stores data in a proper, organised structure so 
# that it is easy to read and understand.

name = "Prashant"
marks = 95

with open("student.txt", "w") as file:
    file.write(f"Student Name: {name}\n")
    file.write(f"Marks: {marks}\n")