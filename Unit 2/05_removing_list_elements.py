"""Topic 23: Remove items with remove(), pop(), and del."""

fruits = ["Apple", "Banana", "Mango", "Orange"]

fruits.remove("Mango")

print(fruits)


fruitss = ["Apple", "Banana", "Mango", "Orange"]
removed = fruitss.pop(2)

print(fruitss)
print(removed)

fruitsss = ["Apple", "Banana", "Mango", "Orange"]
del fruitsss[1]

print(fruitsss)

fruitssss = ["Apple", "Banana", "Mango", "Orange"]
del fruitssss[0:2]

print(fruitssss)
