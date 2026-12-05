# 1. What is String Slicing?
# Exam-ready definition:

# String slicing is the process of extracting
# a portion of a string by specifying a starting 
# index and an ending index.


# string_name[start : stop : step]

name = "PYTHON"

print(name[0:3])
print(name[1:5])
print(name[4:])
print(name[2:])

name = "PYTHON"
print(name[0:6:2])


name = "PYTHON"

print(name[::-1])
print(name[::2])