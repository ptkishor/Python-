"""Topic 32: Hide repeated steps inside a reusable function."""

# Without a helper function, formatting each message could repeat code.
print("Prashant")
print("Marks: 85")

print("Rahul")
print("Marks: 90")

print("Mohit")
print("Marks: 75")


#using hiding redundancy

def show_student(name, marks):
    print("Name:", name)
    print("Marks:", marks)

show_student("Prashant", 85)
show_student("Mohit", 90)
show_student("Rahul", 75)