with open("19student_report.txt", "r") as file:
    data =file.read()

print(data)


with open("19student_report.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()

print(line1)
print(line2)


with open("student_report.txt", "r") as file:
    data = file.read()

details = data.split(",")

print(details)


print(details[0])
print(details[1])
print(details[2])
print(details[3])



marks = int(details[2])

print(marks + 5)

