"""Topic 20: Basic list operators — +, *, in, and not in."""

list1 = [10, 20, 30]
list2 = [40, 50, 60]

result = list1 + list2
print(result)


numbers = [1, 2, 3]
result = numbers * 3

print(result)


subjects = ["Python", "DSA", "OS"]

print("Python" in subjects)
print("Java" not in subjects)


marks = [85, 90, 78, 95, 88]

print(len(marks))

subjects = ["Python", "DSA", "OS"]

for subject in subjects:
    print(subject)

