input_name = input("Enter your name: ")
input_marks = input("Enter your marks: ")

with open("16student.txt", "w") as file:
    file.write(input_name + "\n")
    file.write(str(input_marks))

    