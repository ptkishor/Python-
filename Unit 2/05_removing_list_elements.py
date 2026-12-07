"""Topic 23: Remove items with remove(), pop(), and del."""

tools = ["pencil", "ruler", "eraser", "marker"]
tools.remove("ruler")  # Removes the first matching value.
removed_tool = tools.pop(1)  # Removes and returns the item at index 1.
del tools[0]  # Deletes the item at index 0.

print("Popped item:", removed_tool)
print("Tools remaining:", tools)
