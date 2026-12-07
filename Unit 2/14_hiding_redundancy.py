"""Topic 32: Hide repeated steps inside a reusable function."""

# Without a helper function, formatting each message could repeat code.
def show_result(name, score):
    """Print one student's result in a consistent format."""
    print("Student:", name)
    print("Score:", score)
    print("-" * 20)


show_result("Asha", 82)
show_result("Ben", 77)
