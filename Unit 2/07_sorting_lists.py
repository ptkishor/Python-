"""Topic 25: Sort a list in place or create a sorted copy."""

numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)

numbers = [50, 10, 40, 20, 30]

numbers.sort(reverse=True)

print(numbers)


numbers = [20, 30, 80, 60, 50, 70]

new_numbers = sorted(numbers)

print(new_numbers)
print(numbers)

numbers = [50, 10, 40, 20, 30]

new_numbers = sorted(numbers, reverse=True)

print(new_numbers)