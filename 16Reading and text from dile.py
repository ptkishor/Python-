file = open("16student.txt", "r")

data = file.read()

print(data)

file.close()



with open("16student.txt", "r") as file:
    data = file.readline()
    print(data)


file = open("16student.txt", "r")

data = file.readlines()

print(data)

file.close()


file = open("16marks.txt", "r")

marks = file.read()

file.close()

marks = int(marks)

print(marks + 5)



with open("16student.txt", "r") as file:
    data = file.read()
    print(data)