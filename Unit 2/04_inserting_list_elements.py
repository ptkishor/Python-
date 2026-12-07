"""Topic 22: Insert items with append(), insert(), and extend()."""

queue = ["Asha", "Ben"]
queue.append("Chen")            # Add one item at the end.
queue.insert(1, "Diya")         # Insert before index 1.
queue.extend(["Eli", "Farah"])  # Add several items at the end.

print("Updated queue:", queue)
