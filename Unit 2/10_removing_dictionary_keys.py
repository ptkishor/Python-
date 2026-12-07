"""Topic 28: Remove dictionary entries with del, pop(), and clear()."""

inventory = {"pens": 12, "books": 5, "folders": 3}
del inventory["folders"]       # Delete by key.
removed_count = inventory.pop("books")  # Remove and return its value.

print("Removed book count:", removed_count)
print("Remaining inventory:", inventory)

# clear() removes all entries from a dictionary.
temporary = {"example": 1}
temporary.clear()
print("After clear():", temporary)
