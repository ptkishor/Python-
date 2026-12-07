"""Topic 20: Basic list operators — +, *, in, and not in."""

morning = ["English", "Python"]
afternoon = ["Maths", "Science"]

# + joins lists and * repeats a list.
all_classes = morning + afternoon
revision_plan = ["Read notes"] * 3

print("Combined classes:", all_classes)
print("Repeated plan:", revision_plan)
print("Is Python scheduled?", "Python" in all_classes)
print("Is History missing?", "History" not in all_classes)
