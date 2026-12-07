"""Topic 21: Replace list items using an index or a slice."""

marks = [72, 81, 68, 90]
print("Original marks:", marks)

# Index assignment replaces one item.
marks[2] = 75
print("After replacing index 2:", marks)

# Slice assignment can replace a range of items.
marks[0:2] = [78, 84]
print("After replacing the first two items:", marks)
