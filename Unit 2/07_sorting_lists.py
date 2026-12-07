"""Topic 25: Sort a list in place or create a sorted copy."""

marks = [76, 92, 68, 85]
print("Original order:", marks)

ascending = sorted(marks)  # Returns a new sorted list.
descending = sorted(marks, reverse=True)
print("Ascending copy:", ascending)
print("Descending copy:", descending)

marks.sort()  # Changes the original list.
print("Original after sort():", marks)
