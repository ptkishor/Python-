with open("16student.txt", "w") as file:
    file.write("Prashant\n")
    file.write("Python Programming\n")


marks = 95

with open("16student.txt", "w") as file:
    file.write(str(marks))



with open("16student.txt", "a") as file:
    file.write("\n90")

    
