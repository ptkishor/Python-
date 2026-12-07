name = input("Enter your name: ")
roll_number = input("Enter your roll number: ")
marks = input("Enter your marks: ")
subject = input("Enter your subject: ")

with open ("student_report.txt", "w") as file:
    file.write(f"Studen name: {name}\n")
    file.write(f"Roll Number: {roll_number}\n")
    file.write(f"marks: {marks}\n")
    file.write(f"subject: {subject}\n")