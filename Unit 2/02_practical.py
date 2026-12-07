"""Practical for Topic 20: Basic list operators."""

list1 = [10, 20, 30]
list2 = [40, 50, 60]

result = list1 + list2
print(result)

print(list1 * 2)

print(20 in list1)
print(100 not in list1)

print(len(list1 + list2))

for list in list1 + list2:
    print(list)
