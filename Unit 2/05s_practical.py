"""Practical for Topic 23: Removing list elements."""

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

fruits.remove("Mango")

removed = fruits.pop(1)

del fruits[-1]

print(fruits)
print(removed)