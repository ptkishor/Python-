"""Practical for Topic 33: Program complexity."""

n = int(input("Enter a number: "))

count = 0

for i in range(1, n + 1):
    print(i)
    count += 1
    

print("Total iteration", count)

