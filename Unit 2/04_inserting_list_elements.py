"""Topic 22: Insert items with append(), insert(), and extend()."""
fruits = ["Apple", "Banana", "Mango"]

#Suppose we want to add "Orange" to this list.

fruits.append("Orange", "bs")

print(fruits)

# Remember: append() always adds the element at the end.

fruits.insert(2, "Grapes")

print(fruits)


# Extend

a = [10, 20, 30]
b = [40, 50]

a.extend(b)

print(a)


numbers = [10, 20, 30]

numbers.append(40)
numbers.insert(1, 15)

print(numbers)