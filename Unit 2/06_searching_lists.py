"""Topic 24: Search a list with in, index(), and count()."""

fruits = ["Apple", "Banana", "Mango", "Orange"]

if "Mango" in fruits:
    print("Fruits Found")
else:
    print("Fruits not Found")


numbers = [10, 20, 30, 40]

print(20 in numbers)
print(90 in numbers)


numbers = [10, 20, 30, 40]

print(50 not in numbers)
print(20 not in numbers)

# index() method

fruits = ["Apple", "Banana", "Mango", "Orange"]

position = fruits.index()

print(position)